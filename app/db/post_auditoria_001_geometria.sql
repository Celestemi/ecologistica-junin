-- Compatibilidad con instalaciones anteriores. Integrada como migración 010.
ALTER TABLE rutas_detalle
ADD COLUMN IF NOT EXISTS geometria_tramo geometry(LINESTRING, 4326);
