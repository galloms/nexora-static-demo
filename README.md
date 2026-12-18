# Nexora · Prueba estática

Prototipo aislado del backend. Solo contiene JSON de prueba y un clip sintético de cuatro segundos generado con FFmpeg; no incluye catálogos de terceros, cuentas, credenciales ni enlaces de proveedores.

El ID de prueba es diferente para no sustituir la instalación real.

## Publicación

Este repositorio es una prueba independiente de GitHub Pages, sin datos del addon de producción. La URL prevista del manifiesto es `https://galloms.github.io/nexora-static-demo/manifest.json`. La disponibilidad depende del estado de despliegue.

## Comprobaciones

- Manifest, catálogo, metadatos, episodio.
- MP4 H.264 y lista HLS **pregrabada**, no un canal en vivo.
- Subtítulos VTT asociados al stream y rutas básicas de subtítulos.
- No se anuncia búsqueda ni paginación dinámica. GitHub Pages no puede ejecutar Python, autenticar ni renovar enlaces. No implementa combinaciones arbitrarias de extras de subtítulos.
- Comprobar CORS, MIME de video/HLS, instalación y reproducción en Nuvio y Stremio antes de cualquier reemplazo.

El video se aloja aquí solamente para una prueba breve. No retransmitir contenido real desde Pages; distribuye únicamente JSON y enlaces para los cuales exista autorización explícita y que no incluyan credenciales, cookies ni tokens privados. No exportar URLs temporales o autenticadas del backend.

Validación local: `python validate_demo.py`. Después de publicar, abrir los recursos y comprobar sus cabeceras HTTP y el comportamiento en los clientes.
