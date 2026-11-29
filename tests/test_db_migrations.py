"""Ejecutor de migraciones SQL: no partir bloques dollar-quoted."""

from app.db.migrations import _split_sql


async def test_migrated_catalog_matches_orm_columns_keys_and_constraints(client):
    from sqlalchemy import Float, inspect
    from app.core.database import engine
    from app.models.domain import Base

    def check(connection):
        inspector=inspect(connection)
        for name,table in Base.metadata.tables.items():
            actual={column['name']:column for column in inspector.get_columns(name)}
            assert set(actual)==set(table.columns.keys()),name
            assert set(inspector.get_pk_constraint(name)['constrained_columns'])=={column.name for column in table.primary_key},name
            expected={(column.name,fk.target_fullname) for column in table.columns for fk in column.foreign_keys}
            actual_fks={(local,f"{fk['referred_table']}.{remote}") for fk in inspector.get_foreign_keys(name)
                for local,remote in zip(fk['constrained_columns'],fk['referred_columns'])}
            assert expected==actual_fks,name
            unique={tuple(item['column_names']) for item in inspector.get_unique_constraints(name)}|{
                tuple(item['column_names']) for item in inspector.get_indexes(name) if item['unique']}
            for column in table.columns:
                reflected=actual[column.name]
                assert column.nullable==reflected['nullable'],(name,column.name)
                original_type,actual_type=column.type,reflected['type']
                # PostgreSQL refleja FLOAT sin precisión como DOUBLE PRECISION.
                assert (isinstance(original_type,Float) and isinstance(actual_type,Float)) or (
                    original_type.compile(dialect=connection.dialect)==actual_type.compile(dialect=connection.dialect)),(name,column.name)
                if column.unique: assert (column.name,) in unique,(name,column.name)
    async with engine.connect() as connection:
        await connection.run_sync(check)


def test_split_sql_preserves_do_dollar_blocks() -> None:
    script = """
        ALTER TABLE vehiculos ADD COLUMN IF NOT EXISTS x INT;
        DO $$ BEGIN
            ALTER TABLE vehiculos ADD CONSTRAINT ck_x CHECK (x > 0);
        EXCEPTION WHEN duplicate_object THEN NULL;
        END $$;
        SELECT 1;
        """
    parts = _split_sql(script)
    assert len(parts) == 3
    assert parts[0].startswith("ALTER TABLE vehiculos")
    assert "DO $$ BEGIN" in parts[1]
    assert parts[1].rstrip().endswith("END $$")
    assert parts[2] == "SELECT 1"


def test_split_sql_two_do_blocks_like_migration_007() -> None:
    script = """
        ALTER TABLE pedidos ADD COLUMN IF NOT EXISTS estado_ubicacion VARCHAR(32);
        DO $$ BEGIN
            ALTER TABLE pedidos ADD CONSTRAINT ck_a CHECK (true);
        EXCEPTION WHEN duplicate_object THEN NULL;
        END $$;
        DO $$ BEGIN
            ALTER TABLE pedidos ADD CONSTRAINT ck_b CHECK (true);
        EXCEPTION WHEN duplicate_object THEN NULL;
        END $$;
        CREATE INDEX IF NOT EXISTS idx_x ON pedidos (id);
        """
    parts = _split_sql(script)
    assert len(parts) == 4
    assert parts[0].startswith("ALTER TABLE pedidos")
    assert "ck_a" in parts[1]
    assert "ck_b" in parts[2]
    assert "CREATE INDEX" in parts[3]
