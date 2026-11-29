"""Administración de cuentas y asignación transaccional de conductores."""

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import require_roles
from app.core.database import get_db
from app.models.domain import Vehiculo
from app.models.enums import RolUsuario
from app.models.identity import Usuario
from app.models.operations import AsignacionConductor
from app.schemas.auth import LoginRequest, UsuarioRead
from app.services.access import record
from app.services.active_plan import lock_route_state
from app.services.passwords import hash_password
from app.services.vehicle_state import is_available_for_routing

router = APIRouter(prefix="/api/v1", tags=["personal"])
MANAGERS = (RolUsuario.ADMIN, RolUsuario.OPERADOR)


def staff_roles(*roles: RolUsuario):
    return require_roles(*roles, accion="personal_denegado", detail="Tu rol no puede realizar esta operación de personal.")


class AccountCreate(LoginRequest):
    nombre: str = Field(min_length=2, max_length=120)
    rol: RolUsuario


class AccountUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    activo: bool | None = None
    rol: RolUsuario | None = None
    clave: str | None = Field(default=None, min_length=12, max_length=72)


class Assignment(BaseModel):
    vehiculo_id: int | None = Field(default=None, gt=0)


class DriverRead(UsuarioRead):
    vehiculo_id: int | None = None


@router.get("/usuarios", response_model=list[UsuarioRead])
async def accounts(offset: int = Query(0, ge=0), limite: int = Query(50, ge=1, le=200),
    session: AsyncSession = Depends(get_db),
    _: Usuario = Depends(staff_roles(RolUsuario.ADMIN, RolUsuario.AUDITOR))):
    return list(await session.scalars(select(Usuario).order_by(Usuario.id).offset(offset).limit(limite)))


@router.post("/usuarios", response_model=UsuarioRead, status_code=201)
async def create_account(body: AccountCreate, session: AsyncSession = Depends(get_db),
    actor: Usuario = Depends(staff_roles(RolUsuario.ADMIN))):
    if len(body.clave.encode("utf-8")) > 72 or len(body.clave) < 12:
        raise HTTPException(status_code=400, detail="La contraseña requiere 12 caracteres y un máximo de 72 bytes.")
    if await session.scalar(select(Usuario.id).where(Usuario.correo == body.correo)):
        raise HTTPException(status_code=409, detail="El correo ya está registrado.")
    user = Usuario(nombre=body.nombre.strip(), correo=body.correo, rol=body.rol, clave_hash=hash_password(body.clave))
    session.add(user)
    await record(session, correo=actor.correo, usuario=actor, accion="cuenta_creada", detalle=f"Perfil {body.rol.value}.")
    await session.commit()
    return user


@router.patch("/usuarios/{user_id}", response_model=UsuarioRead)
async def update_account(user_id: int, body: AccountUpdate, session: AsyncSession = Depends(get_db),
    actor: Usuario = Depends(staff_roles(RolUsuario.ADMIN))):
    await lock_route_state(session)
    user = await session.scalar(select(Usuario).where(Usuario.id == user_id).with_for_update())
    if user is None:
        raise HTTPException(status_code=404, detail="La cuenta no existe.")
    if user_id == actor.id and (body.activo is False or body.rol not in (None, RolUsuario.ADMIN)):
        raise HTTPException(status_code=409, detail="No puedes retirar tus propios permisos de administración.")
    for field in ("activo", "rol"):
        value = getattr(body, field)
        if value is not None:
            setattr(user, field, value)
    if body.clave:
        if len(body.clave.encode("utf-8")) > 72:
            raise HTTPException(status_code=400, detail="La contraseña supera 72 bytes.")
        user.clave_hash = hash_password(body.clave)
    if not user.activo or user.rol != RolUsuario.CONDUCTOR:
        await session.execute(update(AsignacionConductor).where(AsignacionConductor.usuario_id == user_id).values(activa=False))
    await record(session, correo=actor.correo, usuario=actor, accion="cuenta_actualizada", detalle=f"Cuenta interna {user_id}.")
    await session.commit()
    return user


@router.get("/conductores", response_model=list[DriverRead])
async def drivers(session: AsyncSession = Depends(get_db),
    _: Usuario = Depends(staff_roles(*MANAGERS, RolUsuario.AUDITOR, RolUsuario.GERENTE))):
    rows = await session.execute(select(Usuario, AsignacionConductor.vehiculo_id).outerjoin(AsignacionConductor,
        (AsignacionConductor.usuario_id == Usuario.id) & AsignacionConductor.activa.is_(True))
        .where(Usuario.rol == RolUsuario.CONDUCTOR, Usuario.activo.is_(True)).order_by(Usuario.nombre).limit(200))
    return [DriverRead(**UsuarioRead.model_validate(user).model_dump(), vehiculo_id=vehicle_id) for user, vehicle_id in rows]


@router.patch("/conductores/{user_id}/vehiculo", response_model=DriverRead)
async def assign_driver(user_id: int, body: Assignment, session: AsyncSession = Depends(get_db),
    actor: Usuario = Depends(staff_roles(*MANAGERS))):
    await lock_route_state(session)
    user = await session.get(Usuario, user_id)
    if user is None or not user.activo or user.rol != RolUsuario.CONDUCTOR:
        raise HTTPException(status_code=400, detail="Elige una cuenta de conductor activa.")
    if body.vehiculo_id is not None:
        vehicle = await session.get(Vehiculo, body.vehiculo_id)
        if vehicle is None or not is_available_for_routing(vehicle):
            raise HTTPException(status_code=400, detail="El vehículo no está disponible.")
        conflict = await session.scalar(select(AsignacionConductor.id).where(AsignacionConductor.vehiculo_id == vehicle.id,
            AsignacionConductor.activa.is_(True), AsignacionConductor.usuario_id != user.id))
        if conflict:
            raise HTTPException(status_code=409, detail="El vehículo ya tiene un conductor asignado.")
    await session.execute(update(AsignacionConductor).where(AsignacionConductor.usuario_id == user.id).values(activa=False))
    if body.vehiculo_id is not None:
        session.add(AsignacionConductor(usuario_id=user.id, vehiculo_id=body.vehiculo_id, activa=True))
    await record(session, correo=actor.correo, usuario=actor, accion="conductor_asignado", detalle=f"Conductor {user.id}; vehículo {body.vehiculo_id}.")
    await session.commit()
    return DriverRead(**UsuarioRead.model_validate(user).model_dump(), vehiculo_id=body.vehiculo_id)
