"""Alta inicial interactiva; no modifica una cuenta existente."""

import argparse
import asyncio
from getpass import getpass

from sqlalchemy import select

from app.core.database import async_session_factory, engine
from app.models.enums import RolUsuario
from app.models.identity import Usuario
from app.schemas.auth import LoginRequest
from app.services.passwords import hash_password


async def create(correo: str, nombre: str, clave: str):
    async with async_session_factory() as session:
        if await session.scalar(select(Usuario.id).where(Usuario.correo == correo)):
            raise ValueError("La cuenta ya existe; no se modificó su contraseña.")
        session.add(Usuario(correo=correo, nombre=nombre, rol=RolUsuario.ADMIN, clave_hash=await asyncio.to_thread(hash_password, clave)))
        await session.commit()
    await engine.dispose()
    print("Cuenta administradora creada.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--correo", required=True)
    parser.add_argument("--nombre", required=True)
    args = parser.parse_args()
    password = getpass("Contraseña inicial (mínimo 12 caracteres): ")
    if len(password) < 12 or len(password.encode("utf-8")) > 72 or password != getpass("Repite la contraseña: "):
        raise ValueError("Contraseñas distintas o longitud inválida (12 caracteres a 72 bytes).")
    validated = LoginRequest(correo=args.correo, clave=password)
    asyncio.run(create(validated.correo, args.nombre.strip(), validated.clave))
