# Manual técnico del Atlas Electoral de Costa Rica
**Distribución 1.0.0 · guía de mantenimiento**

## Arquitectura y responsabilidades

| Componente | Entrada | Salida y contrato |
| --- | --- | --- |
| Cuaderno generador | Nueve libros Excel y `recursos/`; carpeta de trabajo en la raíz | `index.html`, `.nojekyll`, `salidas/datos/` y paquetes de bases |
| Adaptador electoral | Hojas `Resultados` y `Totales` de los libros electorales normalizados | Llaves por elección, arena, ronda, nivel, ámbito y código territorial |
| `recursos/atlas_pipeline.py` | Resultados, candidaturas, fórmulas y declaratorias | Limpieza, tablas de cobertura, métricas, normalización nominal y productos analíticos |
| Recursos territoriales y partidarios | Geometría provincial, códigos de lugar, identidad de partido y divisas | Agregaciones, resultados locales, mapas y perfiles partidarios |
| Ensamblado de interfaz del notebook | Plantillas, CSS, JavaScript, Plotly y datos | Menú, sesiones de pestañas, navegación temática y gráfica, ampliación, vista dividida y exportaciones |
| Consola del Explorador | Catálogo de tablas, SQLite comprimido, SQLite/WASM y Python | Consulta por tabla, resultados tabulares y traspaso al Visualizador |
| `scripts/preparar_pages.py` | `index.html` y ZIP público comprobado | Carpeta estática aislada con HTML, `.nojekyll` y bases públicas descargables |
| GitHub Actions | Archivos revisados en `main` | Artefacto Pages y publicación al entorno `github-pages` |

El orden de celdas es parte de la implementación. Varias capas refieren anclas de HTML/JS de etapas anteriores. Antes de renombrar una función, clase, plantilla o recurso, localice todos sus consumidores en el notebook y en `recursos/`. Los identificadores históricos internos pueden seguir apareciendo en código por compatibilidad.

### Datos y contratos

- Los libros electorales separan Presidencia y Diputaciones. Presidencia admite segunda ronda y un ámbito exterior cuando está documentado. Nacional, provincia, cantón, distrito y exterior se distinguen por nivel y llave.
- Los indicadores nacionales se calculan como cocientes de totales compatibles. Las siete provincias tienen peso por sus numeradores y denominadores, no un promedio simple de porcentajes. Las cifras territoriales excluyen exterior. Cada módulo documenta el ámbito usado.
- Diferencie votos válidos, blancos y nulos, emitidos, padrón y abstención. Los emitidos analíticos reconciliados se distinguen del dato fuente cuando hay discrepancias. Los ceros observados y las ausencias conservan semánticas distintas.
- Para representación legislativa, contraste escaños y padrón mediante el indicador descriptivo documentado en el Atlas. La regla jurídica de reparto requiere su propio insumo poblacional y normativo.
- No infiera voto individual cruzado de una brecha agregada. El voto del partido presidencial electo compara su primera ronda con sus votos legislativos. La segunda ronda determina el ganador cuando corresponde.
- Para composición territorial calcule el denominador por arena, escala y ronda. Conserve empates y cobertura variable. En «Ambas» los porcentajes de Presidencia y Diputaciones usan denominadores propios. El criterio de ganador definitivo corresponde a la consulta nacional.
- Las candidaturas se identifican por persona normalizada, elección, cargo, arena, partido y territorio según el módulo. Use declaratorias para confirmar diputaciones electas. Los apellidos compartidos y los nombres de partido reutilizados requieren evidencia adicional; documente cada regla de enlace.
- Conserve la codificación documental de papeletas, arena, ronda y ámbito. La relación con blancos y nulos se muestra en términos descriptivos.

### Fuentes y privacidad

Mantenga las fuentes de trabajo en una ubicación autorizada. Antes de incorporar una fuente, registre nombre, procedencia, período, tamaño, SHA-256, hoja y cambio de esquema. Compare los catálogos y controles generados bajo `salidas/datos/` con los de la ejecución previa. Registre qué productos deben actualizarse si cambia una fórmula, color, identidad, denominador o esquema.

La copia de descarga de Pages está en `publicacion/Atlas_Bases_Electorales_Publicas.zip`. El preparador lee el ZIP de trabajo y escribe un archivo público distinto. La base de candidaturas legislativas incluye una columna «Cédula» que se excluye de la descarga pública. «Identificación TSE» en los libros de papeletas identifica material documental. La detección automática cubre encabezados de identificación personal esperados y no sustituye revisar nuevos campos, hojas ocultas, comentarios, adjuntos, metadatos y valores. Revise también los archivos ya rastreados y el historial del repositorio por separado de la publicación Pages.

## Regeneración local

1. En la raíz del proyecto, cree un entorno Python 3.11 o 3.12 e instale `requirements-dev.txt`. Seleccione ese kernel en JupyterLab.
2. Confirme que los nueve libros y `recursos/` correspondan al corte analítico. Los archivos temporales `~$…` de Office se excluyen de la resolución; los duplicados reales requieren seleccionar una sola fuente válida.
3. Reinicie el kernel y ejecute todas las celdas en orden. Preste atención a los controles de conciliación, tamaños y catálogos del generador. El mensaje «Atlas listo» corresponde al ensamblado público.
4. Abra la salida mediante HTTP para probar también la vista dividida y la descarga auxiliar. El cuaderno produce el sitio en la raíz. Sirva únicamente la carpeta estática preparada al validar la distribución pública.

```bash
python -m pip install -r requirements-dev.txt
python -m jupyterlab Atlas_Electoral_Generador.ipynb
python scripts/preparar_pages.py --preparar-bases
python scripts/preparar_pages.py --salida _site
python -m http.server 8000 --directory _site
```

Para una segunda prueba use una carpeta de salida vacía. El preparador verifica el HTML no vacío y dentro del tamaño esperado para Git, las marcas de datos/consola y que estén los nueve libros. Reescribe el enlace de descarga en la copia preparada; la URL relativa funciona también bajo el prefijo del proyecto de GitHub Pages.

### Capas del navegador

- Plotly y las series principales se distribuyen en la página. La interfaz reconstruye el estado al cambiar sección y aplica filtros globales y locales. Las vistas guardadas en JSON representan consultas; al cambiar claves de estado, documente la compatibilidad.
- La vista dividida mantiene dos paneles de consulta y permite intercambiarlos. Los cambios de rutas deben probarse bajo un subdirectorio, con el código de sección, el estado de cada panel y la navegación de retorno.
- La interfaz usa índices de títulos para búsqueda y saltos. Al incorporar una figura, déle título, contexto, el registro de datos de exportación adecuado y un ancla navegable.
- Los accesos PNG, SVG, CSV y JSON dependen del tipo de visualización. Una tarjeta nominal, una tabla HTML, un gráfico Plotly y un mapa tienen rutas de exportación distintas. Verifique los datos junto con su vista y denominador.
- SQL ejecuta consultas locales sobre SQLite mediante WASM. El primer uso de Python requiere acceso de red a Pyodide y pandas. La consola se ejecuta del lado del visitante y el resultado enviado al Visualizador mantiene el código y las tablas consultadas cuando están disponibles.

## Publicación y recuperación

En GitHub, configure **Settings → Pages → Build and deployment → Source → GitHub Actions**. Revise en GitHub Desktop los cambios de `main`, incluidas las modificaciones previamente pendientes. Para la publicación directa se requieren el HTML, el ZIP público y el flujo; el repositorio local puede contener otras fuentes o derivados con su propia política de acceso.

El flujo de [Pages](../.github/workflows/pages.yml) valida la distribución y publica solo su directorio preparado. El proceso puede iniciarse por cambios pertinentes en `main` o desde Actions con **Run workflow**. El entorno de despliegue es `github-pages`. La versión desplegada debe coincidir con el commit aprobado. Para recuperar una publicación, vuelva a aplicar los archivos de un commit verificado y ejecute el flujo. No haga un force-push para resolver una incidencia ordinaria.

### Matriz mínima de validación

| Caso | Evidencia de aceptación |
| --- | --- |
| Entrada y navegación | Inicio y guía, búsqueda, retorno, pestañas, filtros, sección y selección local |
| Vista dividida | Competencia y Partidos y territorio visibles, intercambio de paneles y salida |
| Resultados electorales | Mapas y tablas en 2026, Presidencia con y sin exterior cuando aplica, y una elección de segunda ronda |
| Territorios | Comparación nacional y provincia/cantón/distrito en ambas arenas, rótulos y descargas |
| Personas | Trayectoria conocida, correspondencia nominal, tarjetas y descarga de registros |
| Sexo y papeletas | Ambas arenas según población, enlaces normativos, ausencia documental y ronda |
| Consola y Visualizador | SQL, primer uso de Python con red, envío de resultado al Visualizador y exportación |
| Publicación | Respuesta del sitio, carga bajo subruta, descarga del ZIP público y verificación de sus nueve miembros |
| Accesibilidad | Navegación por teclado, controles visibles al ampliar texto, legibilidad a 320 px y en vista dividida |

### Diagnóstico de fallos comunes

| Síntoma | Comprobación y recuperación |
| --- | --- |
| Varias bases compatibles | Revise los nombres de los libros de la carpeta y su rol. Conserve los libros originales en custodia. |
| `Worksheet named 'Resultados' not found` | Compruebe que se usaron los libros normalizados que contienen `Resultados` y `Totales`. |
| El sitio muestra un puntero de Git LFS | Compruebe `git check-attr filter -- index.html` y verifique los bytes del archivo rastreado. La ruta vigente es `index.html`. |
| Error 404 al descargar datos | Compruebe que la etapa preparó `salidas/Atlas_Bases_Electorales_Publicas.zip` junto al HTML y que la URL es relativa. |
| El primer uso de Python falla | Inspeccione red y consola del navegador, recargue Pyodide y compruebe SQL por separado. |
| Diferencia de datos entre dos publicaciones | Compare hashes de fuentes, ámbito territorial, variables, rondas, versiones del código y universo del indicador. |

El flujo de mantenimiento utiliza `1.0.0` para esta primera distribución estable. Documente el contrato de tablas y parámetros antes de clasificar un cambio como compatible. Registre protocolos de revisión y aprobación institucional por separado de la autoría y del trabajo técnico.
