# Manual técnico del Atlas Electoral de Costa Rica
**Arquitectura, contratos y operación · 1.0.0**

[Compilación](#contrato-de-compilación-del-cuaderno) · [Mapa de código](#mapa-de-mantenimiento-del-código) · [Datos y claves](#contratos-de-claves-y-campos) · [SQL y Python](#explorador-sql-y-python) · [Despliegue](#publicación-y-recuperación)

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

[Compilación del cuaderno](#contrato-de-compilación-del-cuaderno) · [Explorador, SQL y Python](#explorador-sql-y-python) · [Despliegue y recuperación](#publicación-y-recuperación) · [Control de edición pública](#lista-de-comprobación-para-una-edición-pública)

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

El paquete de consulta de Pages está en `publicacion/Atlas_Bases_Electorales_Publicas.zip`. Valide el esquema del ZIP y del catálogo SQLite antes de desplegar. El Atlas usa identificadores internos para vincular candidaturas y trayectorias. El identificador documental de una papeleta pertenece al registro de la fuente.

## Regeneración local

Desde un clon con las dependencias de desarrollo instaladas, ejecute `python recursos/verificar_notebook.py` para probar el recorrido completo. El verificador copia los archivos rastreados a un directorio temporal, completa la fuente de candidaturas desde el ZIP público, ejecuta las celdas de código en orden y prepara el artefacto de Pages. El comando usa la copia de trabajo actual del repositorio.

El ZIP público de consulta contiene los nueve libros de la distribución. Para ensayar la regeneración en una copia del repositorio, extraiga el libro de candidaturas legislativas de ese paquete. Para reproducir un corte específico, verifique antes la procedencia de cada insumo y las reglas de conciliación nominal documentadas para ese corte. La prueba con los libros de consulta verifica que el sitio se genera. La reproducción exacta de los cruces nominales depende del mismo corte de insumos y de las reglas con que se generó el HTML publicado.

```bash
unzip -n publicacion/Atlas_Bases_Electorales_Publicas.zip   Base_Final_Candidaturas_Diputaciones_1953-2026.xlsx
```

La regeneración local puede producir un ZIP de trabajo que se ignora en Git. La tarea de Pages valida y distribuye el paquete público de consulta.

1. En la raíz del proyecto, cree un entorno Python 3.11 o 3.12 e instale `requirements-dev.txt`. Seleccione ese kernel en JupyterLab.
2. Confirme que los nueve libros y `recursos/` correspondan al corte analítico. Los archivos temporales `~$…` de Office se excluyen de la resolución; los duplicados reales requieren seleccionar una sola fuente válida.
3. Reinicie el kernel y ejecute todas las celdas en orden. Preste atención a los controles de conciliación, tamaños y catálogos del generador. El mensaje «Atlas listo» corresponde al ensamblado público.
4. Abra la salida mediante HTTP para probar también la vista dividida y la descarga auxiliar. El cuaderno produce el sitio en la raíz. Sirva únicamente la carpeta estática preparada al validar la distribución pública.

```bash
python -m pip install -r requirements-dev.txt
python -m jupyterlab Atlas_Electoral_Generador.ipynb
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

## Contrato de compilación del cuaderno

Esta referencia usa los nombres de las funciones del cuaderno. Los números de celda de Jupyter pueden cambiar cuando se insertan secciones.

| Paso | Punto de entrada | Qué revisar antes de seguir |
| --- | --- | --- |
| 1. Resolver insumos | `resolver_bases_atlas`, variables `PROJECT_DIR`, `DATA_DIR`, `FILES` y `OUTPUT_DIR` | Un libro por rol. Validar la ruta de salida y la procedencia de cada libro. |
| 2. Resolver identidades | `_identity_inventory`, `_identity_resolve`, `_identity_prepare` | Inventario de variantes, ambigüedades y reglas de persona. Mantener las excepciones separadas de la capa pública. |
| 3. Construir tablas | `build_dataset(DATA_DIR, OUTPUT_DIR / "datos")` | Conciliación territorial, cobertura por arena, ronda y elección, y controles sobre candidaturas y electos. |
| 4. Ensamblar interfaz | `build_atlas_interface`, `localize_data_explorer`, `atlas_integrar_consultas` y `patch_party_sections` | La inserción depende de anclas únicas. Corregir los productores o consumidores del ancla cuando se renombra. |
| 5. Construir consulta local | `build_atlas_console_database` | Nueve libros y CSV de `salidas/datos`. Validar catálogo, encabezados, tipos y exclusiones de campos. |
| 6. Generar HTML | `render_atlas_publico`, `publish_atlas_publico` y `build_atlas_publico` | Una plantilla y una instancia por bloque de consola, catálogo y datos. Reemplazo del HTML mediante archivo temporal. |
| 7. Preparar distribución | `scripts/preparar_pages.py` y `.github/workflows/pages.yml` | El HTML producido, el ZIP público y los archivos de la carpeta servida corresponden al mismo corte. |

`recursos/atlas_pipeline.py` contiene las rutinas base para extracción electoral, normalización nominal y métricas. El cuaderno aplica también capas de compatibilidad y transformaciones posteriores. Para identificar qué implementación llega al navegador, siga la llamada final `build_atlas_publico()` hacia atrás. `recursos/atlas_interfaz.js` ayuda a localizar plantillas como `atlasDataWorkbench()`; contraste su contenido con los reemplazos del ensamblado y con el HTML generado.

Para comparar una regeneración con la publicación vigente, conserve hashes de los insumos y revise `manifest_fuentes.json`, `control_integracion_territorial.json`, `territorio_auditoria.json` y `control_publicacion.json` en `salidas/datos/`. Los controles de ejecución no sustituyen una validación de cifras. El HTML puede cambiar por marcas de compilación. Compare también esquemas, conteos, series de control y archivos efectivamente servidos.

### Grano de las tablas y conciliación

| Tabla o familia | Grano que debe declararse | Validación |
| --- | --- | --- |
| `votos`, `leg_resultados`, `pres_resultados` | Elección × arena × ronda × territorio/ámbito × partido | Contrastar suma partidaria y válidos en el mismo universo. Separar territorial, exterior y nacional con exterior. |
| `totales`, `metricas` | Unidad de escrutinio o resumen por elección, arena y ronda, según tabla | Verificar selección del nivel y observar el denominador efectivo. Controlar explícitamente blancos, nulos y emitidos reportados. |
| `escanos`, `representacion_territorial` | Asignación legislativa por elección y unidad de representación | Comprobar la magnitud histórica y los cambios de asignación. El padrón es el comparador descriptivo. |
| Candidaturas, fórmulas y electos | Registro de candidatura o resultado confirmado según fuente | Distinguir propietaria, suplente, cargo, persona, fórmula, condición electa y trazabilidad documental. |
| `territorio_*` y liderazgos | Área o relación territorial especificada por el archivo | Validar continuidad de códigos, empates, niveles y denominadores antes de comparar períodos o arenas. |
| Papeletas y registros de partido | Documento y período observados por arena/ronda o intervalo de inscripción | Conservar ausencia documental y denominaciones reutilizadas como estados distintos de un cero electoral. |

## Explorador, SQL y Python

### Esquema y empaquetado SQLite

- `atlas_add_workbook()` abre los libros con `openpyxl` en modo de lectura y con valores calculados. Una hoja cuyo nombre es un año se registra como matriz posicional y conserva `fila_excel`. Las otras usan la primera fila no vacía como encabezado.
- `atlas_table()` normaliza encabezados, resuelve colisiones con sufijos, aplica alias a campos derivados y deja constancia del vínculo en `columnas_atlas`. Valida campos excluidos por identificador. Convierte tipos de CSV y conserva como texto campos de identidad y códigos territoriales reconocidos. Crea un índice por `anio` cuando la tabla supera 10 000 filas y cuenta con esa columna.
- `catalogo_atlas(tabla, grupo, archivo, hoja, filas, notas)` y `columnas_atlas(tabla, columna, campo, orden)` son los contratos de procedencia. Prefijos de las hojas fuente: `leg`, `pres`, `cand_leg`, `cand_pres`, `dip_electas`, `pap_leg`, `pap_pres`, `partidos` y `registro`. Los derivados se nombran por el archivo CSV normalizado.
- El generador usa SQLite temporal y gzip con `mtime=0`, e incorpora los bytes en `atlas-console-db`. También incorpora `atlas-console-assets` y `atlas-console-catalog`. Si cambia el esquema, pruebe el catálogo, los ejemplos de código y los consumidores de columnas. No basta con que el HTML abra.

### Flujo de ejecución y límites

El runtime solicita el motor al ejecutar. `connect()` abre un canal vía `MessageChannel` hacia el puente del iframe. El puente administra workers por lenguaje. El worker descomprime el payload con `DecompressionStream`. SQL carga sql.js y WASM incorporados con `PRAGMA query_only = ON`. Python carga Pyodide 0.28.3, pandas y sqlite3 desde el CDN indicado en el cuaderno y monta su base inmutable en memoria. Las ejecuciones se correlacionan por identificador. Reiniciar el lenguaje interrumpe ese worker y elimina su contexto.

| Salida o función | Comportamiento que debe probarse |
| --- | --- |
| SQL | Prefijos admitidos `SELECT`, `WITH` y `EXPLAIN`. El informe de procedencia examina el plan SQLite para lecturas identificables. |
| Resultados tabulares de consola | Hasta 1 000 filas y 100 columnas en los bloques SQL y DataFrame. Valide que la salida avise al recortar. El CSV de un bloque trabaja con esas filas. |
| `tabla()`, `sql()`, `columnas()` | La carga en pandas puede ser mayor que su vista previa. Pruebe consulta parametrizada, tabla inexistente y esquema. |
| `combinar()` | Unión interna, descarte de claves incompletas, rechazo ante duplicados coincidentes a ambos lados, prefijo de origen para campos unidos y columna de procedencia en un apilado. |
| `descargar_csv()` de Python | Límite de dos millones de celdas y 16 MiB de CSV. Pruebe el nombre de archivo, el encabezado y la neutralización de texto interpretable como fórmula de hoja de cálculo. |
| `graficar()` | Usa como máximo los primeros 1 000 pares del DataFrame. En el Visualizador, verifique ejes válidos, filtros de nulos numéricos, cambio de tipo y retorno al resultado original. |
| Centro de datos | Filtros y exportación usan su selección propia. Compruebe las tres operaciones, las cuatro reducciones y los límites de 120 filas en pantalla y 80 categorías de columnas en el cruce. |

### Cambios en una sección, una descarga o un filtro

1. Localice el identificador de sección y la función que produce el panel. Si hay un parche posterior en el cuaderno, edite su fuente y verifique el marcado generado.
2. Registre el conjunto de datos, ámbito, filtro, grano, numerador, denominador y tratamiento de ausencias. En tablas y exportaciones use el mismo conjunto efectivo que ve el visitante.
3. Recompile y pruebe el módulo en su ruta normal, en pestaña adicional y en cada lado de la vista dividida. Cambie año, territorio y ámbito. Compruebe el regreso desde una vista enfocada.
4. Conserve títulos descriptivos, alt o nombres accesibles, orden de controles, foco de teclado y texto de ayuda. Compruebe que búsqueda e índice conduzcan al panel correcto.
5. Compare el CSV con series o celdas de la gráfica, y consulte su versión PNG/SVG cuando esté disponible. Pruebe una selección vacía y un resultado con cero observado.

## Lista de comprobación para una edición pública

1. Prepare el directorio estático en limpio y valide su lista de archivos. Revise por separado el contenido que GitHub sirve como código fuente en la etiqueta. Un archivo excluido del artefacto Pages puede seguir en la rama y en sus archivos históricos.
2. Audite los libros, los ZIP anidados, las salidas derivadas y el SQLite incorporado para verificar que las exclusiones son efectivas. Conserve las fuentes de custodia según su régimen de acceso.
3. Verifique los encabezados y tipos de las dos tablas ancla de la consola, una consulta por nivel y ronda, una unión y una exportación. Compare los conteos con el CSV correspondiente.
4. Confirme los enlaces públicos y el estado de Actions. Registre el hash de commit, la etiqueta, el corte de las fuentes, el resultado de la prueba de despliegue y el commit anterior verificado que serviría para restaurar.
5. Publique la edición con un resumen funcional y un enlace estable a Pages una vez aprobado el contenido de la etiqueta.

## Mapa de mantenimiento del código

El punto de entrada reproducible es [Atlas_Electoral_Generador.ipynb](../Atlas_Electoral_Generador.ipynb). La instantánea auditada contiene 129 celdas, 63 de código. Use los nombres de función para localizar bloques entre ediciones. El cuaderno puede extraer recursos incorporados cuando faltan y conserva los archivos preexistentes. Una copia de trabajo con recursos de otro corte puede producir mezclas. Prepare cada regeneración en un directorio limpio y revise el manifiesto de los recursos conservados.

| Capa | Archivos | Responsabilidad |
| --- | --- | --- |
| Lectura y conciliación | `atlas_pipeline.py`, `atlas_fastxlsx.py`, `conciliar_resultados.py` | Normalización de hojas, lectura de Excel y conciliación de indicadores. El agregador consume resultados y totales con granos distintos. |
| Geografía y jerarquías | `atlas_territorio.py`, `atlas_datos_territoriales.py`, `atlas_geography.py`, `atlas_integracion.py`, `integrar_territorios.py`, `costaricaprovincias.geojson` | Niveles, claves territoriales, métricas, liderazgos y geometría. El código puente genera e integra los recursos que consumen los visores. |
| Historia electoral y partidos | `atlas_historico.py`, `atlas_historico_v14.py`, `atlas_estudio_partidos.py`, `atlas_figuras_partidos.py`, `atlas_partidos_territorio.js` | Series, clasificación por arena y cobertura, apoyo territorial, resúmenes y transiciones. Los perfiles combinan los datos derivados con las divisas y paletas de `recursos/`. |
| Eventos y trayectorias | `atlas_outcomes.py`, `atlas_trayectorias.js`, bloque `_identity_*` del cuaderno | Eventos, enlaces persona–elección, recurrencia, movimientos, puentes de carrera y resultados. Mantenga la procedencia nominal antes de combinar eventos. |
| Plantilla y vistas | `atlas_template.html`, `atlas_final.js`, `atlas_integracion_territorial.js`, `atlas_interfaz_base.js`, `atlas_interfaz.js`, `atlas_exploracion.js`, `atlas_explorador_territorial.js` y sus estilos | Registro de vistas, tablas, figuras, filtros, consulta territorial y selección. La plantilla inyecta `atlas-data`; las extensiones enriquecen o reemplazan bloques. |
| Navegación y presentación | `atlas_navegacion.js`, `atlas_presentacion.js`, `atlas_presentacion.css`, `build_atlas_interface` y `patch_workspaces` | Menú, vista inicial, guía, búsqueda, saltos, pestañas, apertura y retorno en modo dividido. |
| Puntos de integración | `publicar_interfaz.py`, `construir_interfaz.py`, `completar_interfaz.py`, `publicar_aplicacion.py`, `atlas_enhancements.py` | Ensamblados intermedios y anclas que se consumen en celdas posteriores. Para publicar la edición vigente use el cierre del cuaderno y el preparador de Pages. |
| Compatibilidad técnica | `atlas_v3.js`, `atlas_v12.js`, `atlas_v14.js`, `atlas_v22_public.js/.css`, `atlas_v23_4_territorio.js`, `atlas_visual_extensions.js`, `atlas_territorio.js/.css` | Capas conservadas por el generador. Revise referencias transitivas y anclas del HTML antes de retirar un nombre interno. |
| Consulta programable | `build_atlas_console_database`, `ATLAS_CONSOLE_JS`, `ATLAS_WORKER_BRIDGE`, `ATLAS_WORKER_JS` y `ATLAS_CONSOLE_PYTHON` | Catálogo, normalización de esquemas, base SQLite, mensajería, ejecución local, descargas y transferencia al Visualizador. |
| Productos públicos | `index.html`, `publicacion/`, `scripts/preparar_pages.py` y `.github/workflows/pages.yml` | Salida versionada, ZIP de consulta, preparación y publicación de los archivos servidos. |
| Material de referencia | `docs/`, `assets/screenshots/`, `assets/branding/`, `scripts/generar_portada.py`, `CITATION.cff`, `LICENSE`, `NOTICE.md` | Catálogo, capturas, portada real, licenciamiento y cita. Las capturas representan estados de la aplicación y pueden envejecer sin que cambie el cálculo. |

`recursos/*.txt` incluye fragmentos consumidos por los ensambladores y material de presentación. Identifique los puntos de entrada y sus consumidores antes de renombrar un fragmento. Los documentos históricos en `recursos/` sirven para trazabilidad de decisiones; el manual y el cuaderno vigente orientan la operación.

### Rutas de interfaz y tablas de referencia

| Vista | Clave de navegación | Tablas o recursos que permiten verificarla |
| --- | --- | --- |
| Inicio y guía | `intro` | Plantilla, navegación y presentación. Ruta de inicio sin filtros de serie. |
| Panorama | `panorama` | `metricas`, oferta de partidos y recurrencia nominal. |
| Participación | `participacion` | `totales`, `metricas`, `territorio_metricas` y cobertura presidencial. |
| Competencia | `competencia` | `metricas`, `votos` y resultado presidencial definitivo. |
| Presidencia / diputaciones | `dualidad` | `panel`, `votos` y `territorio_quiebre`. |
| Padrón y escaños | `representacion` | `representacion_territorial`, `totales` y `escanos`. |
| Votos y escaños | `representacion_voto` | `votos`, `escanos`, `metricas` y `oferta_partidos`. |
| Presidencia y Asamblea | `gobierno` | `presidencia_asamblea`, `camara_electa`, `ejecutivo_electo`, `formulas` y resultados territoriales. |
| Partidos y territorio | `partidos` | `alcance_partidos`, `historia_partidos`, `territorio_liderazgos` y composición de diputaciones. |
| Candidaturas | `candidaturas` | `candidaturas`, `eventos` y `resultados_candidaturas`. |
| Sexo y representación | `genero` | `composicion_sexo`, `genero_renovacion`, candidaturas, fórmulas y electos. |
| Personas y trayectorias | `trayectorias` | `eventos`, `movimientos` y `puentes_cargos`. |
| Explorador de personas | `credenciales` | `personas`, `eventos` y `conciliacion_nombres`. |
| Fórmulas presidenciales | `formulas` | `formulas` y `ejecutivo_electo`. |
| Apellidos | `apellidos` | Campos `apellido1` y `apellido2` de eventos y candidaturas. |
| Diseño de papeletas | `papeletas` | `papeletas`, `diseno_papeletas_presidenciales` y métricas electorales. |
| Nombres y cancelaciones | `cancelaciones` | `cancelados`, `reutilizacion_nombres` y `coincidencias_registrales`. |
| Perfiles de partidos | `perfiles` | `historia_partidos`, cobertura, resultados, candidaturas, divisas y paleta. |
| Mapas provinciales | `mapas` | GeoJSON provincial, `territorio_metricas`, votos y representación. |
| Éxito electoral | `outcomes` | `resultados_candidaturas`, `resultados_personas`, `transiciones_resultados`, `antecedentes_cargos_electos` y `puentes_cargos`. |
| Explorador de datos | `datos` | Payload del Centro de datos y base SQLite con tablas fuente y derivadas. |
| Visualizador de datos | `laboratorio` | Resultado de consola o conjunto del análisis activo, según el panel. |
| Metodología y fuentes | `metodo` | Cobertura, manifiestos y notas integradas. |

Los archivos de `salidas/datos/` permiten auditar cifras. El navegador consume objetos compactados y extensiones que se ensamblan durante la compilación. Si cambia un CSV, revalide también el JSON que usa la vista y el SQLite que distribuye la consola.

### Contratos de claves y campos

| Contrato | Campos y criterios |
| --- | --- |
| Resultados por partido | `votos.csv` usa `anio, arena, ronda, provincia, partido` con `partido_fuente`, `votos`, `validos` y `porcentaje`. Filtre una arena y ámbito coherentes al sumar. Conserve el valor original si se concilia una denominación. |
| Totales y métricas | `totales.csv` y `metricas.csv` usan `anio, arena, ronda, provincia` y `ambito`. Distinga `padron`, `emitidos` y `abstenciones` analíticos de sus campos `*_fuente`. Recalcule porcentajes desde el numerador y denominador del ámbito solicitado. |
| Granularidad territorial | `territorio_metricas.csv` usa `year, arena, level, key` y medidas como `padron_analitico`, `abst_pct` y `emip_pct`. Las claves conservan forma textual. Conserve la jerarquía y el ámbito al integrar cantones o distritos. |
| Escaños | `escanos.csv` separa `anio, provincia, partido, escanos`. Contraste conteos con el registro de la cámara electa antes de derivar totales nacionales. |
| Eventos y personas | `id_evento` referencia una candidatura documentada. `id_persona` enlaza eventos compatibles bajo las reglas nominales. Mantenga las grafías fuente y el estado de conciliación. |
| Transiciones | `transiciones_resultados.csv` identifica origen y destino con `id_origen`, `id_destino`, años, cargos y resultados. `movimientos.csv` indica la dimensión y sus extremos. Un flujo puede contar más de un evento por persona. |
| Capas de auditoría | `manifest_fuentes.json` registra insumos. `control_integracion_territorial.json` corresponde al HTML intermedio de integración. `control_publicacion.json` proviene del cierre del cuaderno. Para saber qué se sirve, inspeccione el artefacto de Pages validado. |

### Modificar una gráfica de forma verificable

1. Busque el título en el [catálogo](CATALOGO_VISUAL.md) y ubique el módulo por su clave. Encuentre el constructor y el código que registra su estado y exportación.
2. Trace el dato desde la figura hasta el conjunto que consume. Documente el grano, las llaves, el tratamiento de empates, el período y los campos que pasan a rango/cursor/leyenda.
3. Si modifica el cálculo, compare el conjunto nuevo con el anterior antes de regenerar. Incluya elecciones de control, ausencia de dato, un cero observado y un cambio de ámbito. Registre el impacto en las cifras.
4. Si cambia un constructor Plotly, revise la serie, los trazos, el eje, la escala, la leyenda y el CSV. Para una matriz HTML o SVG propio, pruebe las dimensiones, los totales, el cursor y la exportación por su mecanismo específico.
5. Ejecute el flujo global y pruebe la figura abierta, enfocada y en vista dividida. Pruebe actualizar el filtro y retornar. Actualice la entrada del catálogo si cambia el nombre, la lectura o el selector.

### Auditoría reproducible del sitio preparado

```bash
python -m compileall -q scripts recursos
python scripts/preparar_pages.py --salida _site
python -m http.server 8000 --directory _site
```

Use una salida vacía por ejecución. Abra Inicio y recorra las 22 secciones desde la barra. Controle la consola del navegador y pruebe las variantes de indicadores, escalas, rondas y métodos. Compare las descargas bajo el prefijo del repositorio. La revisión de una página corriendo y una ejecución de todo el cuaderno son pruebas distintas. Para la evidencia de mantenimiento registre el entorno, la revisión de Git, el hash de fuentes, las pantallas cubiertas y los casos pendientes.


### Archivos de ediciones anteriores

- `recursos/atlas_recursos.json` es un inventario local que se regenera al ejecutar el cuaderno. La marca de versión que emite corresponde al paquete de recursos incorporado; la distribución pública se identifica en `CITATION.cff` y en la etiqueta de GitHub.
- Los manifiestos intermedios y las capas JavaScript de compatibilidad conservan sus identificadores técnicos. La fecha del último commit de un archivo no determina si se usa. Antes de retirarlo, localice sus consumidores y repita la prueba de generación en una copia limpia.
- Las 37 capturas WebP son la galería vigente del README. El cuaderno incorpora documentación de respaldo con enlaces a las capturas PNG de la galería anterior.
