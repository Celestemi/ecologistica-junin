# Ámbito geográfico de operación (RF-005)

`operating_area_districts.geojson` incluye los tres polígonos distritales referenciales de Huancayo (120101), Chilca (120107) y El Tambo (120114), en WGS84/SRID 4326. La capa institucional de IGN/IDEP identifica a INEI como fuente. La URL de consulta, fecha y naturaleza referencial figuran en las propiedades del archivo.

El filtro usa estos polígonos, incluidos sus bordes, y conserva las ubicaciones exteriores como pendientes de corrección. Los límites referenciales no acreditan demarcación legal ni restricciones de circulación. La aplicación no necesita una consulta de red para validar cada pedido.

`OPERATING_AREA_GEOJSON_PATH` permite un ámbito personalizado. Un ámbito ya persistido se conserva; el arranque sustituye únicamente el sobre provisional identificado por su etiqueta. `operating_area_dev.geojson` permanece como referencia histórica de ese sobre, sin uso por defecto.

[Capa de origen IGN/IDEP](https://www.idep.gob.pe/geoportal/rest/services/DATOS_GEOESPACIALES/L%C3%8DMITES/FeatureServer/5).
