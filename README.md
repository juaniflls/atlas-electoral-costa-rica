<h1 align="center">Atlas Electoral de Costa Rica</h1>

<p align="center"><strong>Resultados, representación y trayectorias electorales · 1953–2026</strong></p>

<p align="center">
  <a href="https://juaniflls.github.io/atlas-electoral-costa-rica/"><strong>Abrir el Atlas</strong></a> ·
  <a href="docs/CATALOGO_VISUAL.md">Catálogo de gráficas</a> ·
  <a href="docs/MANUAL_TECNICO.md">Manual técnico</a> ·
  <a href="Atlas_Electoral_Generador.ipynb">Cuaderno</a>
</p>

<p align="center">
  <a href="https://github.com/juaniflls/atlas-electoral-costa-rica/releases/tag/v1.0.0"><img src="assets/branding/insignias/version.png" alt="Versión 1.0.0" height="20"></a>
  <a href="#cobertura-y-fuentes"><img src="assets/branding/insignias/cobertura.png" alt="Cobertura 1953–2026" height="20"></a>
  <a href="#cobertura-y-fuentes"><img src="assets/branding/insignias/datos.png" alt="Datos 9 bases" height="20"></a>
  <a href="#20--explorador-de-datos"><img src="assets/branding/insignias/tecnologia.png" alt="Análisis Python + SQL" height="20"></a>
  <a href="LICENSE"><img src="assets/branding/insignias/licencia.png" alt="Licencia Propietaria" height="20"></a>
</p>

<p align="center"><img src="assets/branding/atlas-electoral.png" alt="Portada del Atlas Electoral y dos paneles en vista dividida" width="100%"></p>

## El Atlas

El Atlas integra **19 elecciones, 7 provincias, 9 bases y 22 secciones** para consultar resultados de Presidencia y Diputaciones. Permite comparar territorios y elecciones, seguir trayectorias electorales, contrastar dos consultas en vista dividida y reproducir extracciones con SQL y Python.

Desarrollado por **Juan Ignacio Garbanzo Fallas** en el marco de la Práctica Profesional de Ciencias Políticas en el IFED–TSE. [LinkedIn](https://www.linkedin.com/in/juan-ignacio-garbanzo-fallas-34ba65219) · [GitHub](https://github.com/juaniflls)

### Vistas del Atlas

| Escrutinio provincial | Trayectorias legislativas | Visualizador de datos |
| :---: | :---: | :---: |
| [![Mapa provincial de resultados](assets/screenshots/09-07-mapa-presidencial-provincial-y-voto-en-el-exterior.webp)](assets/screenshots/09-07-mapa-presidencial-provincial-y-voto-en-el-exterior.webp) | [![Flujo de candidaturas entre provincias](assets/screenshots/15-11-movimientos-de-candidaturas-entre-provincias.webp)](assets/screenshots/15-11-movimientos-de-candidaturas-entre-provincias.webp) | [![Análisis de componentes principales](assets/screenshots/33-21-analisis-de-componentes-principales.webp)](assets/screenshots/33-21-analisis-de-componentes-principales.webp) |

## Módulos

| Módulo | Contenido |
| --- | --- |
| **Consulta electoral** | [Panorama](#01--panorama), [Participación](#02--participación), [Competencia](#03--competencia), [Presidencia y Asamblea](#07--presidencia-y-asamblea) y [Mapas provinciales](#18--mapas-provinciales). |
| **Representación y partidos** | [Presidencia / diputaciones](#04--presidencia--diputaciones), [Padrón y escaños](#05--padrón-y-escaños), [Votos y escaños](#06--votos-y-escaños), [Partidos y territorio](#08--partidos-y-territorio) y [Perfiles de partidos](#17--perfiles-de-partidos). |
| **Personas y archivo electoral** | [Candidaturas](#09--candidaturas), [Sexo y representación](#10--sexo-y-representación), [Personas y trayectorias](#11--personas-y-trayectorias), [Explorador de personas](#12--explorador-de-personas), [Fórmulas](#13--fórmulas-presidenciales), [Apellidos](#14--apellidos), [Papeletas](#15--diseño-de-papeletas), [Nombres y cancelaciones](#16--nombres-y-cancelaciones) y [Éxito electoral](#19--éxito-electoral). |
| **Datos reproducibles** | [Explorador de datos](#20--explorador-de-datos), [Visualizador de datos](#21--visualizador-de-datos) y [Metodología y fuentes](#22--metodología-y-fuentes). |

[Guía integrada y vista dividida](#guía-integrada-y-vista-dividida) · [Recorrido por las 22 secciones](#recorrido-completo) · [Definiciones](#definiciones-y-lectura-responsable) · [Publicación](#reproducción-local-y-publicación) · [Licencia y cita](#licencia-y-cita)


## Cobertura y fuentes

El eje temporal comprende **1953, 1958 y las elecciones cuatrienales de 1962 a 2026**: 19 procesos nacionales. El ámbito provincial contiene San José, Alajuela, Cartago, Heredia, Guanacaste, Puntarenas y Limón. Las vistas territoriales usan los cantones y distritos que efectivamente aparecen en las fuentes de cada elección; no proyectan hacia atrás la división territorial actual.

Las segundas rondas presidenciales son una población específica de consulta. No se convierten en procesos legislativos ni se rellenan elecciones sin segunda ronda. La agregación nacional de las vistas comparables corresponde a las siete provincias documentadas; debe atenderse la nota de cobertura del voto exterior.

| Fuente incorporada | Archivo | Aporta |
|---|---|---|
| Resultados legislativos | `Base_Electoral_Diputaciones_1953-2026.xlsx` | Sufragios, escrutinio y resultados por elección y territorio. |
| Resultados presidenciales | `Base_Electoral_Presidencial_1953-2026.xlsx` | Competencia presidencial, rondas y comparación con Diputaciones. |
| Candidaturas legislativas | `Base_Final_Candidaturas_Diputaciones_1953-2026.xlsx` | Personas, cargos, condición de candidatura, partido, provincia, posición y resultado registrado. |
| Fórmulas presidenciales | `Base_Final_Candidaturas_Presidenciales_1953-2026.xlsx` | Presidencia, vicepresidencias y fórmulas documentadas. |
| Diputaciones electas | `Base_Final_Diputaciones_Electas_1953-2026.xlsx` | Cámara electa y verificación de resultados nominales. |
| Diseño de papeletas legislativas | `Base_Final_Diseno_Papeletas_Diputaciones_1953-2026.xlsx` | Características documentales de las papeletas legislativas. |
| Diseño de papeletas presidenciales | `Base_Final_Diseno_Papeletas_Presidenciales_1953-2026.xlsx` | Familias, características y segunda ronda cuando corresponde. |
| Partidos políticos | `Base_Final_Partidos_Politicos_1953-2026.xlsx` | Denominaciones y atributos partidarios documentados. |
| Registros de cancelación | `Base_partidos_cancelados.xlsx` | Denominaciones, fechas e intervalos registrales y coincidencias para revisión. |

Los nueve libros de consulta están disponibles en el [Explorador de datos](#20--explorador-de-datos). El manifiesto del generador registra nombre, tamaño y SHA-256 de los insumos utilizados. La geometría provincial y las divisas de referencia se conservan en `recursos/`; no constituyen una base adicional de resultados electorales. Los nombres de archivo se resuelven mediante las rutinas de compatibilidad del notebook: no es necesario renombrar las fuentes manualmente para cada módulo histórico.

## Cómo se recorre el Atlas

### Controles compartidos

| Control | Función y alcance |
|---|---|
| Desde / Hasta | Delimitar el intervalo de las series y de los resúmenes que usan el periodo. |
| Territorio | Fijar el ámbito compartido de lectura; los visores territoriales añaden su navegación específica. |
| Elección de detalle | Elegir el proceso para mapas, tablas, fórmulas y comparaciones que requieren un año. |
| Texto | Adaptar la legibilidad de la interfaz. |
| Valores visibles | Mostrar u ocultar etiquetas cuando la figura admite esa opción. El cursor conserva el detalle. |
| Restablecer | Recuperar el estado inicial de los controles. |
| Guardar vista / Cargar vista | Conservar y volver a cargar la configuración de consulta admitida por la aplicación. |
| Vista completa | Activa la pantalla completa desde la barra superior, incluso en Inicio. |
| Ampliar gráfica | Enfoca una gráfica o matriz y mantiene sus controles y exportaciones. |
| Vista dividida | Elige qué consulta se muestra a izquierda y derecha, permite intercambiar paneles y volver a las pestañas. |
| Buscar e ir a una gráfica | Abre el índice de secciones y títulos o salta dentro de la sección activa. |
| Más opciones | Reúne tamaño de texto, valores visibles, restablecimiento y gestión de vistas. |
| Pestañas y botón + | Mantener recorridos dentro de la misma aplicación y abrir otros temas. |
| Navegación interna de sección | Acceder a los bloques de una sección extensa y localizar sus gráficas. |

### Guía integrada y vista dividida

Desde **Inicio y guía de uso**, el croquis interactivo explica cada control. Las guías desplegables cubren búsqueda, pestañas, comparación, filtros, gráficas, registros, guardado y exportación. Para comparar dos consultas, abre las pestañas con el botón **+**, elige **Vista dividida** y selecciona el contenido de cada panel.

<details>
<summary>Capturas · 3</summary>

![Vista dividida entre Competencia y Partidos y territorio](assets/screenshots/35-UX-vista-dividida-entre-competencia-y-partidos-y-territorio.webp)

![Gráfica ampliada con pestañas visibles](assets/screenshots/36-UX-grafica-ampliada-con-pestanas-visibles.webp)

![Guía de uso interactiva integrada](assets/screenshots/37-UX-guia-de-uso-interactiva-integrada.webp)

</details>

### Conexiones entre resultados, personas y partidos

Los vínculos contextuales conectan perfiles partidarios, consulta nominal, cartografía, participación, representación y Visualizador de datos. Un nombre identificado puede abrir el Explorador de personas y su historia; un partido puede trasladar su contexto hacia mapas o territorio. Las gráficas que admiten selección nominal permiten revisar las personas o registros que forman un segmento.

No todos los textos impresos son un enlace ni todas las capas visuales tienen el mismo tipo de clic. La identificación depende de que exista correspondencia nominal en el conjunto. La navegación conserva el contexto implementado por cada módulo; una búsqueda general no sustituye la inspección del detalle y de sus notas.

### Orientación visual

- Las matrices históricas sitúan las elecciones en el eje horizontal; las categorías y territorios se leen por filas.
- Las provincias conservan colores de referencia cuando el color identifica territorio; cuando identifica partido o magnitud, la leyenda y el cursor indican su significado.
- En las vistas territoriales se respeta la jerarquía provincia → cantón → distrito para no repetir etiquetas repetidas ni perder contexto.
- Un color de ganador representa el primer lugar por votos; una mayoría de cantones o distritos responde a otro denominador.
- Las exportaciones incorporan título y contexto. La lectura de una figura incluye su subtítulo, notas y tabla de respaldo.

## Recorrido completo

Las tablas describen los controles y las familias de visualizaciones por sección. El [catálogo de gráficas](docs/CATALOGO_VISUAL.md) identifica las figuras por sección, tipo de visualización y variantes de sus controles. La galería conserva las 37 capturas separadas por sección.

### 00 · Inicio y guía de uso

La entrada explica el propósito del Atlas, autoría, contexto, cobertura, fuentes y rutas recomendadas. Sus accesos llevan a participación, territorio, personas y datos; las tarjetas resumen el alcance del producto. Es una orientación para el público, además de las 22 secciones analíticas y documentales siguientes.

Incluye guía de usuario interactiva, control de tamaño de texto y rutas de consulta y exportación.

<details>
<summary>Capturas · 1</summary>

![Inicio del Atlas](assets/screenshots/01-00-inicio-del-atlas.webp)

</details>

### 01 · Panorama

Reconocer los principales cambios en participación, competencia, oferta y representación antes de profundizar en una sección temática.

| Figura, vista o función | Qué permite analizar |
|---|---|
| **Panorama histórico** | Indicadores del periodo y tarjetas de síntesis; las cifras respetan el intervalo seleccionado. |
| **Abstencionismo (%)** | Serie histórica nacional; permite situar las elecciones y comparar el comportamiento temporal. |
| **Número efectivo de partidos** | Evolución de la fragmentación del voto legislativo mediante NEP. |
| **Mujeres: de la candidatura al escaño** | Comparación de la presencia de mujeres en la oferta y entre quienes resultaron electas. |
| **Oferta partidaria y acceso a la Asamblea** | Partidos con participación electoral y partidos que obtuvieron escaños. |
| **Personas candidatas nuevas y recurrentes por elección** | Composición entre primeras apariciones documentadas y personas ya observadas. |
| **Peso de candidaturas recurrentes** | Proporción de recurrencia respecto de la población de cada elección. |
| **Renovación y recurrencia por elección** | Resumen complementario de nuevas apariciones y continuidad nominal. |
| **Organizaciones con votos en ambas arenas** | Comparación de la oferta con resultados documentados en Presidencia y Asamblea. |

**Interacción y lectura:** Intervalo, territorio y elección de detalle. La navegación interna permite llegar a participación, competencia y representación desde la misma lectura inicial.

<details>
<summary>Capturas · 1</summary>

![Panorama histórico y abstencionismo](assets/screenshots/02-01-panorama-historico-y-abstencionismo.webp)

</details>

### 02 · Participación

Comparar participación, abstención y composición de los sufragios desde Costa Rica hasta sus cantones y distritos.

| Figura, vista o función | Qué permite analizar |
|---|---|
| **Series de participación y escrutinio** | Abstencionismo, participación, padrón, emitidos, válidos, blancos y nulos según la medida y arena elegidas. |
| **Comparación entre arenas** | Contraste de Presidencia y Diputaciones con denominadores explícitos; primera ronda para comparabilidad. |
| **Valores provinciales y nacional** | Matriz provincia × elección, junto al total de Costa Rica calculado desde los numeradores y denominadores. |
| **Ranking provincial histórico** | Posiciones provinciales por elección y referencia nacional; la clasificación se distingue del porcentaje observado. |
| **Composición del padrón** | Distribución del electorado entre las siete provincias a lo largo de las elecciones. |
| **Diez primeros territorios** | Vista de los cantones o distritos destacados por el indicador seleccionado. |
| **Matriz territorial completa** | Cantones agrupados por provincia; distritos organizados por provincia y cantón. Los años se leen en el eje horizontal y se conserva la jerarquía territorial. |
| **Comparación de segunda ronda** | Consulta separada de los procesos con segunda ronda presidencial; no se extiende a elecciones legislativas. |

**Interacción y lectura:** Arena, medida, nivel territorial, presentación en cantidades o porcentajes según la vista, selección territorial y rango de elecciones. Los colores provinciales ayudan a mantener el contexto; las marcas de extremos permiten identificar valores destacados.

La comparación nacional presidencial distingue el total nacional con exterior y la serie territorial sin exterior. La marca de cobertura documenta el inicio del voto presidencial en el exterior.

<details>
<summary>Capturas · 1</summary>

![Matriz provincial de abstencionismo legislativo](assets/screenshots/03-02-matriz-provincial-de-abstencionismo-legislativo.webp)

</details>

### 03 · Competencia

Distinguir cantidad de partidos, concentración del voto y competencia efectiva.

| Figura, vista o función | Qué permite analizar |
|---|---|
| **Número efectivo de partidos** | NEP electoral y parlamentario cuando la población dispone de votos y escaños. |
| **Número de partidos frente a partidos efectivos** | Diferencia entre contar organizaciones y ponderar su peso relativo. |
| **Concentración electoral** | Peso del primer lugar y de los dos partidos principales según el indicador disponible. |
| **Comparaciones entre arenas** | Lectura presidencial, legislativa o general dentro del intervalo. |
| **Matrices y comparaciones de competencia** | Variación de los indicadores por provincia y elección; los detalles descargables conservan las observaciones. |
| **Oferta y acceso a representación** | Contraste entre participación electoral y presencia efectiva en la Asamblea. |

**Interacción y lectura:** Indicador de competencia, arena y filtros globales. Los valores del cursor y las descargas permiten identificar el proceso y la escala de cada observación.

**Voto del partido que ganó la Presidencia.** Gráfica conectada por elección con círculos de Presidencia, rombos de Diputaciones, cuotas en votos válidos, diferencia en puntos porcentuales y tabla descargable. Usa siete provincias y el voto presidencial de primera ronda. El asterisco identifica ganadores definidos en segunda ronda. El selector de competencia también ofrece concentración, margen y volatilidad nominal según ámbito.

<details>
<summary>Capturas · 1</summary>

![Voto presidencial y legislativo del partido ganador de la Presidencia](assets/screenshots/04-03-voto-presidencial-y-legislativo-del-partido-ganador-de-la-presidencia.webp)

</details>

### 04 · Presidencia / diputaciones

Comparar las distribuciones agregadas de voto presidencial y legislativo sin atribuir comportamientos individuales.

| Figura, vista o función | Qué permite analizar |
|---|---|
| **Brecha presidencial − legislativa por partido** | Diferencia firmada en puntos porcentuales para una misma denominación y elección. |
| **La brecha a lo largo del tiempo** | Trayectoria temporal de la diferencia de apoyo entre arenas. |
| **Apoyo presidencial frente a legislativo** | Contraste de los porcentajes de voto del partido en las dos arenas. |
| **Divergencia entre distribuciones completas** | Distancia agregada entre las distribuciones partidarias. |
| **Quiebre del voto por provincia y elección** | Matriz histórica de distancia agregada entre Presidencia y Diputaciones. |
| **Ranking provincial del quiebre del voto** | Posición provincial por proceso y columna de promedio global. |
| **Provincias con mayor distancia en la elección de detalle** | Comparación de los siete valores en un mismo proceso. |

**Interacción y lectura:** Partido, elección y periodo. La comparación usa primera ronda presidencial; un resultado agregado diferente no identifica qué personas dividieron su voto.

<details>
<summary>Capturas · 1</summary>

![Ranking provincial del quiebre del voto](assets/screenshots/05-04-ranking-provincial-del-quiebre-del-voto.webp)

</details>

### 05 · Padrón y escaños

Examinar el peso del electorado y la distribución territorial de las diputaciones.

| Figura, vista o función | Qué permite analizar |
|---|---|
| **Distribución del padrón legislativo** | Peso de cada provincia en el electorado nacional. |
| **Escaños por provincia** | Magnitud de cada circunscripción y cambios en la asignación documentada. |
| **Peso en padrón frente a peso en escaños** | Comparación de ambas participaciones porcentuales. |
| **Sobre/subrepresentación relativa al padrón** | Brecha entre proporción de escaños y proporción de padrón en la elección seleccionada. |
| **Historia de la brecha escaños–padrón** | Series de las siete provincias con colores consistentes. |
| **Ranking provincial histórico** | Matriz 1–7 por elección y ranking global derivado del promedio de brechas firmadas. |
| **Ranking provincial de detalle** | Orden de las provincias en el proceso seleccionado. |

**Interacción y lectura:** Elección de detalle e intervalo. Los hitos de redistribución ayudan a contextualizar los cambios; una brecha territorial no equivale a una evaluación causal del sistema electoral.

<details>
<summary>Capturas · 1</summary>

![Representación territorial relativa al padrón](assets/screenshots/06-05-representacion-territorial-relativa-al-padron.webp)

</details>

### 06 · Votos y escaños

Estudiar la conversión de los sufragios legislativos en representación partidaria.

| Figura, vista o función | Qué permite analizar |
|---|---|
| **Votos y escaños por partido** | Comparación de porcentajes de sufragios y de diputaciones. |
| **Prima o déficit de representación** | Diferencia entre porcentaje de escaños y porcentaje de votos. |
| **Desproporcionalidad a través del tiempo** | Índice de Gallagher con las distribuciones completas. |
| **Fragmentación electoral y parlamentaria** | Comparación de fragmentación del voto y de la cámara. |
| **Voto válido destinado a partidos sin diputaciones** | Puntos y tallos proporcionales; el complemento corresponde al voto a partidos con representación. |
| **Líder de votos legislativos: votos frente a escaños** | Peso electoral y bancada del partido que recibió más votos legislativos. |
| **Partido presidencial electo: voto legislativo y bancada** | El partido del ganador definitivo de la Presidencia se observa en la arena legislativa. |
| **Voto presidencial a partidos sin diputaciones** | Serie histórica de voto presidencial correspondiente a partidos sin escaños legislativos. |

**Interacción y lectura:** Vista de arenas, partido y filtros temporales. Los votos a partidos sin diputaciones no se interpretan como ausencia de representación jurídica de las personas votantes.

<details>
<summary>Capturas · 1</summary>

![Voto válido a partidos sin diputaciones](assets/screenshots/07-06-voto-valido-a-partidos-sin-diputaciones.webp)

</details>

### 07 · Presidencia y Asamblea

Consultar el escrutinio territorial y su contexto con un mapa provincial siempre disponible.

| Figura, vista o función | Qué permite analizar |
|---|---|
| **Mapa provincial de resultados** | Ganador por provincia de la elección, arena y ronda vigentes; seleccionar una provincia abre su resultado total. |
| **Votos por organización política** | Barras horizontales con cantidades o porcentajes y espacio para los nombres partidarios. |
| **Resultados por territorio y organización política** | Matriz comparativa por provincias, cantones o distritos dentro del ámbito elegido. |
| **Tarjetas de escrutinio** | Válidos, emitidos, participación, abstencionismo, blancos y nulos del territorio seleccionado. |
| **Consulta del resultado total** | Resultado nacional, provincial, cantonal o distrital con su propio contexto territorial. |
| **Exploración por cantones y distritos** | Descenso voluntario desde el total; agrupación de distritos por provincia y cantón. |
| **Identificación nominal y contexto legislativo** | Vínculos disponibles a diputaciones y personas documentadas en el contexto del resultado. |
| **Fórmula presidencial electa** | Tarjetas de la fórmula ganadora con vínculos nominales a Presidencia y vicepresidencias. |
| **Composición partidaria de la Asamblea** | Representación de la cámara electa y de sus bancadas. |
| **Cámara por provincia** | Agrupación de diputaciones nominales por las siete circunscripciones y registro completo de la Asamblea. |
| **Presidencia, líder legislativo y primera bancada** | Identificación de tres resultados que pueden corresponder a partidos diferentes. |
| **Escaños provinciales del partido presidencial** | Composición territorial de la bancada del partido ganador de la Presidencia. |
| **Comparador cartográfico entre arenas** | Voto presidencial, legislativo y brecha del partido seleccionado; distribución y tendencia contextual. |

**Interacción y lectura:** Elección, Presidencia o Diputaciones, ronda solo cuando corresponde a Presidencia, provincia, cantón, distrito, total o comparación territorial y modo de presentación. El mapa se apila sobre el resultado para evitar recortes. El botón de regreso al total de Costa Rica y la navegación territorial permiten recuperar el contexto.

El hemiciclo permite resaltar una bancada y recorrer la historia en sincronía con los mapas. La tarjeta de exterior permite consultar su resultado por separado cuando existe.

<details>
<summary>Capturas · 2</summary>

![Composición de la Asamblea y fórmula presidencial electa](assets/screenshots/08-07-composicion-de-la-asamblea-y-formula-presidencial-electa.webp)

![Mapa presidencial provincial y voto en el exterior](assets/screenshots/09-07-mapa-presidencial-provincial-y-voto-en-el-exterior.webp)

</details>

### 08 · Partidos y territorio

Distinguir quién recibe más votos de quién domina una mayor cantidad de unidades territoriales.

| Figura, vista o función | Qué permite analizar |
|---|---|
| **Partido más votado** | Matriz histórica provincia/cantón/distrito × elección con identificación partidaria y colores. |
| **Predominio de cantones por provincia** | Para cada provincia y elección: partido con más primeros lugares cantonales, unidades ganadas / unidades observadas y porcentaje. |
| **Predominio de distritos por provincia** | La misma lectura usando los distritos efectivamente observados en cada proceso. |
| **Diferencias: votos provinciales y predominio territorial** | Coincidencias, diferencias y empates entre ganador provincial y partido con más cantones o distritos; conserva los nombres y denominadores. |
| **Composición de los primeros lugares electorales** | Resumen nacional de victorias territoriales por partido dentro del intervalo. |
| **Composición por provincia** | Las siete provincias en una visualización conjunta de sus primeros lugares; composición porcentual y cantidades auditables. |
| **Bastiones y concentración del voto** | Diferencia entre apoyo local y cuota nacional del partido en la misma arena y elección. |
| **Matriz de competencia territorial** | Lectura comparada de fortaleza local y resultados observados. |
| **Persistencia histórica de la fortaleza** | Continuidad de la ventaja y primeros lugares a lo largo de las elecciones. |
| **Oferta partidaria por arena y cobertura** | Clasificación de participación presidencial, legislativa o ambas; cobertura legislativa de una, varias o siete provincias. |
| **Evolución histórica de partidos** | Series y matrices configurables de identidades, candidaturas y diputaciones por categorías observadas. |
| **Transiciones entre participaciones** | Origen y destino, composición del flujo y matriz de cambios de clasificación entre participaciones consecutivas. |
| **Participación electoral única y cohortes** | Composición y matrices de organizaciones observadas en un solo proceso y recorridos de clasificación. |
| **Composición de diputaciones por participación partidaria** | Resultados electos según participación presidencial y cobertura legislativa observada. |

**Interacción y lectura:** Arena, dimensión territorial, lectura provincial por votos/cantones/distritos, periodo y partido según bloque. Las segundas rondas se exploran separadamente. Las descargas de composición pueden ser individuales o conjuntas; el alcance de cada botón acompaña a la figura. Una victoria en una provincia puede diferir de la mayoría de sus cantones o distritos, y la cobertura observada no certifica escala jurídica.

**Lectura nacional.** Matrices de primeros lugares por votos, predominio territorial y diferencias. Para Presidencia se puede comparar primera ronda con ganador definitivo. **Composición en ambas arenas.** Disponible en las cuatro escalas, con denominadores propios, barras de resumen, comparación provincial, consulta por partido y elección, y detalle de empates. Las comparaciones subnacionales entre arenas usan primera ronda presidencial.

<details>
<summary>Capturas · 2</summary>

![Comparación de primeros lugares provinciales por arena](assets/screenshots/10-08-comparacion-de-primeros-lugares-provinciales-por-arena.webp)

![Composición por partido, elección y arena](assets/screenshots/11-08-composicion-por-partido-eleccion-y-arena.webp)

</details>

### 09 · Candidaturas

Explorar la oferta nominal y las características de las listas legislativas.

| Figura, vista o función | Qué permite analizar |
|---|---|
| **Evolución del tamaño de las listas** | Número de candidaturas registradas por elección y ámbito. |
| **Posiciones de lista** | Distribución de posiciones y condición de candidatura. |
| **Candidaturas, encabezamientos y escaños** | Contraste de oferta, primeras posiciones y resultados documentados. |
| **Mujeres por posición de lista** | Presencia de mujeres dentro del orden de las candidaturas. |
| **De la postulación propietaria al escaño** | Relación entre candidaturas propietarias y resultados electos. |
| **Experiencia electoral registrada** | Primeras apariciones y recurrencias dentro de la cobertura disponible. |
| **Catálogo nominal de candidaturas** | Tarjetas y búsqueda de nombres, partidos, cargos y resultados; CSV de la selección. |

**Interacción y lectura:** Población, condición propietaria/suplente, sexo, partido, resultado, trayectoria y texto libre según vista. Los nombres identificados permiten abrir el Explorador de personas.

<details>
<summary>Capturas · 1</summary>

![Exploración nominal de candidaturas](assets/screenshots/12-09-exploracion-nominal-de-candidaturas.webp)

</details>

### 10 · Sexo y representación

Comparar composición de la oferta y acceso documentado a los cargos por sexo.

| Figura, vista o función | Qué permite analizar |
|---|---|
| **Composición por sexo a través del tiempo** | Participación relativa de cada categoría dentro de la población seleccionada. |
| **Composición entre candidaturas electas** | Distribución por sexo de las personas electas en cada elección. |
| **Composición entre candidaturas no electas** | Distribución equivalente entre las postulaciones sin elección registrada. |
| **Dentro de cada sexo: electas y no electas** | El denominador cambia a las candidaturas de cada sexo; no confundir con la composición del conjunto de personas electas. |
| **Tasa de elección por sexo** | Resultados electos respecto de candidaturas en cada grupo. |
| **Número de registros por sexo** | Cantidades documentadas, complementarias a las composiciones. |
| **Consulta nominal de segmentos** | Selección de una parte de la gráfica para reconocer las candidaturas que aportan al resultado. |
| **Hitos institucionales** | Referencias normativas contextualizan las series legislativas sin modificar los datos. |

**Interacción y lectura:** Población, partido y filtros globales; los clics conservan año, sexo y resultado en la consulta nominal. Los valores desconocidos se distinguen de los ceros.

Las series por sexo distinguen poblaciones presidenciales y legislativas. Incluyen hitos normativos, enlaces a sus fuentes y denominadores por elección.

<details>
<summary>Capturas · 1</summary>

![Composición por sexo en la primera vicepresidencia](assets/screenshots/13-10-composicion-por-sexo-en-la-primera-vicepresidencia.webp)

</details>

### 11 · Personas y trayectorias

Reconstruir recorridos nominales entre candidaturas, elecciones, partidos, provincias y cargos.

| Figura, vista o función | Qué permite analizar |
|---|---|
| **Doble postulación: evolución histórica** | Casos persona–elección con candidatura a diputación y a un cargo de fórmula presidencial. |
| **Composición de la doble postulación por cargo nacional** | Presidencia, primera y segunda vicepresidencia se distinguen en su relación con diputaciones. |
| **Matriz provincia × elección de doble postulación** | Cantidades, totales provinciales y total Costa Rica con una escala compartida. |
| **Concentración territorial de dobles postulaciones** | Distribución de casos por provincia de la candidatura legislativa. |
| **Éxito legislativo en la doble postulación** | Proporción que resultó electa a diputación dentro de esos casos. |
| **Resultados simultáneos de las postulaciones dobles** | Relación de los resultados documentados en ambos cargos. |
| **Movilidad provincial** | Matriz de movimientos y flujos entre provincias para candidaturas legislativas. |
| **Flujos entre participaciones consecutivas** | Cambios y continuidad de partido, provincia o cargo; un enlace cuenta transiciones documentadas. |
| **Matriz de trayectorias entre cargos** | Incluye repetir el mismo cargo en años diferentes. |
| **Consulta nominal de recorridos** | Personas que forman cada flujo y enlaces a su historial completo. |
| **Matrices de doble postulación por cargo** | Casos totales y diputaciones electas para cada cargo nacional, con visor nominal y ceros observados. |
| **Auditoría de dobles postulaciones con partidos distintos** | Casos que requieren revisar la correspondencia de denominaciones entre los cargos. |
| **Historias completas de la selección** | Relación nominal y cronología de personas presentes en los filtros. |

**Interacción y lectura:** Población, origen, destino, cargo, resultado, sexo y partido según el análisis. Una persona puede aportar varias transiciones; los casos no se equiparan automáticamente a personas distintas. El antecedente de 1990 se documenta sin atribuciones jurídicas automáticas.

<details>
<summary>Capturas · 3</summary>

![Evolución histórica de las dobles postulaciones](assets/screenshots/14-11-evolucion-historica-de-las-dobles-postulaciones.webp)

![Movimientos de candidaturas entre provincias](assets/screenshots/15-11-movimientos-de-candidaturas-entre-provincias.webp)

![Tarjetas de casos de doble postulación](assets/screenshots/16-11-tarjetas-de-casos-de-doble-postulacion.webp)

</details>

### 12 · Explorador de personas

Reunir la trayectoria electoral documentada de una persona en un solo perfil.

| Figura, vista o función | Qué permite analizar |
|---|---|
| **Búsqueda avanzada** | Nombre completo y filtros de población, sexo, partido, cargo, resultado y trayectoria disponibles. |
| **Perfil electoral nominal** | Nombre, cobertura del registro y resumen de participaciones, cargos o resultados. |
| **Historia electoral completa** | Tarjetas cronológicas con año, cargo, partido, provincia y resultado. |
| **Cronología visual de candidaturas y resultados** | Línea de tiempo de los eventos documentados. |
| **Recorrido electoral de la persona** | Cambios de cargo, partido o provincia que constan en la base. |
| **Contexto de cada participación** | Acceso al contexto partidario y territorial cuando existe correspondencia. |

**Interacción y lectura:** Selector nominal y búsqueda; otros módulos pueden abrir directamente la identidad seleccionada. Los vínculos se basan en la conciliación nominal, no en una verificación civil exhaustiva.

<details>
<summary>Capturas · 1</summary>

![Perfil electoral nominal y cronología](assets/screenshots/17-12-perfil-electoral-nominal-y-cronologia.webp)

</details>

### 13 · Fórmulas presidenciales

Identificar las fórmulas que compitieron en una elección y abrir las trayectorias de sus integrantes.

| Figura, vista o función | Qué permite analizar |
|---|---|
| **Fórmulas que compitieron por elección** | Una tarjeta por fórmula, con color partidario, partido y condición de fórmula electa o candidatura registrada. |
| **Presidencia y vicepresidencias** | Tres posiciones de cada fórmula; los nombres enlazan al Explorador de personas cuando hay identificación nominal. |
| **Presidencias electas: recorrido histórico** | Lectura de las presidencias electas documentadas. |
| **Consulta nominal presidencial** | Búsqueda y filtros dentro de la población presidencial, con exportación de registros. |
| **Resumen documental de la elección** | Fórmulas, integrantes y resultados de la fuente sin duplicar la cuadrícula de fórmulas. |

**Interacción y lectura:** Elección y consulta nominal. Se conserva la visualización con colores y vínculos; no se muestran dos versiones repetidas de la misma cuadrícula.

<details>
<summary>Capturas · 1</summary>

![Fórmulas y cronología de presidencias electas](assets/screenshots/18-13-formulas-y-cronologia-de-presidencias-electas.webp)

</details>

### 14 · Apellidos

Explorar coincidencias nominales entre personas distintas y facilitar la revisión de posibles conexiones documentales.

| Figura, vista o función | Qué permite analizar |
|---|---|
| **Coincidencias por personas distintas** | Ranking de apellidos que se repiten entre identidades nominales, evitando contar cada candidatura como una persona adicional. |
| **Persona de referencia** | Permite escoger una persona histórica y explorar coincidencias de sus apellidos con otras personas. |
| **Apellidos coincidentes por elección** | Serie temporal de presencia de coincidencias documentadas. |
| **Personas que comparten un apellido** | Tarjetas de las identidades relacionadas con vínculos a sus perfiles; la persona de referencia se excluye de sus propias coincidencias. |
| **Contexto partidario, cargos y resultados** | Filtros y resumen del universo para comparar apellidos dentro de poblaciones diferentes. |
| **Consulta nominal y descarga** | Lista de registros que respalda la exploración y exportación del resultado. |

**Interacción y lectura:** Población, criterio de coincidencia, persona de referencia, apellido, sexo, partido y resultado según el bloque. Compartir uno o dos apellidos no demuestra parentesco ni la existencia de una familia política.

<details>
<summary>Capturas · 1</summary>

![Tabla de coincidencias de apellidos](assets/screenshots/19-14-tabla-de-coincidencias-de-apellidos.webp)

</details>

### 15 · Diseño de papeletas

Relacionar características documentadas de las papeletas presidenciales y legislativas con su contexto histórico.

| Figura, vista o función | Qué permite analizar |
|---|---|
| **Historia de las características registradas** | Matriz elección × característica de diseño y codificación documental. |
| **Características de la elección de detalle** | Tabla de provincias y variables presentes en la fuente. |
| **Comparación de voto no válido y diseño** | Lecturas descriptivas entre características registradas y blancos/nulos; no atribuyen causalidad. |
| **Recursos documentales** | Material de referencia disponible y distinción de reconstrucciones cuando corresponde. |

**Interacción y lectura:** Elección y característica. La matriz no sustituye el facsímil original; una ausencia documental no equivale a ausencia del elemento impreso.

Presidencia y Diputaciones tienen codificación propia. La evolución presidencial separa las rondas; la figura de distribución relaciona indicadores de escrutinio con la característica documental seleccionada.

<details>
<summary>Capturas · 2</summary>

![Familias de diseño de papeletas por elección y ronda](assets/screenshots/20-15-familias-de-diseno-de-papeletas-por-eleccion-y-ronda.webp)

![Diseño de papeletas y distribución del voto no válido](assets/screenshots/21-15-diseno-de-papeletas-y-distribucion-del-voto-no-valido.webp)

</details>

### 16 · Nombres y cancelaciones

Examinar denominaciones partidarias y registros administrativos sin asumir continuidad jurídica por similitud del nombre.

| Figura, vista o función | Qué permite analizar |
|---|---|
| **Cronología de nombres y cancelaciones** | Intervalos registrales por denominación y estado documentado. |
| **Denominaciones con múltiples registros** | Nombres presentes en más de un registro, con sus diferencias documentales. |
| **Registros cuyo intervalo comprende cada elección** | Serie de intervalos registrales observados en cada proceso. |
| **Tiempo entre cancelación e inscripción del mismo nombre** | Distancia entre eventos registrados de denominaciones iguales. |
| **Palabras en los nombres partidarios** | Frecuencias de componentes nominales dentro de las organizaciones observadas. |
| **Coincidencias entre registros electorales y administrativos** | Tabla para revisar correspondencias sin convertir una etiqueta compartida en identidad jurídica. |

**Interacción y lectura:** Estado registral, filtro de denominaciones y periodo de lectura según vista. Las fechas y vacíos se conservan como datos de la fuente.

<details>
<summary>Capturas · 1</summary>

![Cronología de nombres y cancelaciones](assets/screenshots/22-16-cronologia-de-nombres-y-cancelaciones.webp)

</details>

### 17 · Perfiles de partidos

Consolidar lo documentado sobre una denominación y conectarlo con el resto del Atlas.

| Figura, vista o función | Qué permite analizar |
|---|---|
| **Selector e identidad visual** | El selector del partido y la tarjeta con su bandera aparecen primero. La divisa se presenta como referencia visual, sin certificar su uso por homónimos en cada año. |
| **Apoyo electoral del nombre seleccionado** | Trayectoria presidencial y legislativa del porcentaje de votos válidos. |
| **Bancada a través del tiempo** | Diputaciones electas documentadas para el partido. |
| **Distribución provincial del apoyo** | Comparación del peso electoral entre provincias. |
| **Cobertura efectiva de candidaturas** | Presencia legislativa observada en el territorio. |
| **Dónde encabeza cantones y distritos** | Matriz provincial × elección del porcentaje de unidades donde obtuvo primer lugar, con unidades ganadas y observadas. |
| **Candidaturas y escaños** | Oferta nominal y resultados electos por elección. |
| **Representación por sexo** | Composición por sexo de las candidaturas del partido. |
| **Personas del partido** | Tarjetas y enlaces a perfiles nominales relacionados. |
| **Registros y tablas del perfil** | Elecciones observadas, candidaturas, diputaciones y coincidencias registrales según la cobertura. |
| **Explorar el partido en el Atlas** | Navegación contextual a territorio, mapas, participación, representación y personas con el partido seleccionado. |
| **Presencia entre ganadores nacionales** | Resultados nacionales y personas electas a la Presidencia bajo la denominación seleccionada. |
| **Fórmulas presidenciales del partido** | Participaciones de la organización en el ámbito nacional, con su consulta documental. |
| **Resumen territorial del apoyo legislativo** | Valores provinciales y posición del partido en primeros lugares cantonales y distritales. |

**Interacción y lectura:** Un único selector partidario, intervalo y territorio. Los subpaneles de territorio, representación y personas complementan el perfil consolidado. Las cifras registrales pueden tener cobertura temporal distinta, indicada en la tarjeta.

<details>
<summary>Capturas · 1</summary>

![Perfil de partido y cantones encabezados](assets/screenshots/23-17-perfil-de-partido-y-cantones-encabezados.webp)

</details>

### 18 · Mapas provinciales

Comparar medidas de las siete provincias, sus cambios y su evolución dentro de una vista cartográfica conectada.

| Figura, vista o función | Qué permite analizar |
|---|---|
| **Mapa de valores provinciales** | Participación, abstencionismo, votos u otras medidas compatibles con el modo y partido seleccionados. |
| **Cambio respecto de otra elección** | Diferencia provincial entre el proceso de detalle y la referencia. |
| **Comparar dos elecciones** | Valores de ambos procesos junto al cambio correspondiente. |
| **Brecha presidencial y legislativa** | Diferencia firmada para un partido o distancia agregada cuando se compara el conjunto. |
| **Representación relativa al padrón** | Relación entre peso provincial en el electorado y escaños, con denominadores identificados. |
| **Ranking provincial asociado al mapa** | Orden de las siete provincias para la medida actual. |
| **Explorar una provincia** | Tarjetas del valor actual, referencia y variación; selección por mapa o botones provinciales. |
| **Evolución provincial** | Trayectorias temporales de la medida que acompaña al mapa. |
| **Valores provinciales del mapa** | Tabla descargable que respalda la cartografía. |
| **Conexiones contextuales** | Abrir participación, competencia, laboratorio y el resultado provincial relacionado. |

**Interacción y lectura:** Arena, modo, medida, partido, elección de referencia y provincia. Los faltantes se mantienen como tales; la brecha de un partido no se confunde con la distancia entre distribuciones completas. Esta sección es distinta del visor de escrutinio de la sección 07.

<details>
<summary>Capturas · 1</summary>

![Evolución comparada de la participación provincial](assets/screenshots/24-18-evolucion-comparada-de-la-participacion-provincial.webp)

</details>

### 19 · Éxito electoral

Distinguir resultados de candidaturas, personas electas, intentos previos y antecedentes de sus carreras.

| Figura, vista o función | Qué permite analizar |
|---|---|
| **Resultados de candidaturas por elección** | Distribución entre electas y no electas para la población seleccionada. |
| **Resultado de personas** | Resumen por personas nominales distintas, separado del conteo de candidaturas. |
| **Tasa de elección por experiencia y movilidad** | Contraste descriptivo de grupos de trayectoria. |
| **Carrera de candidaturas no electas** | Qué resultados posteriores se observan dentro de la cobertura. |
| **Elecciones disputadas entre quienes repitieron** | Distribución del número de años electorales distintos. |
| **Ruta hasta la primera elección exitosa** | Incluye el universo completo y distingue las personas nunca observadas como electas. |
| **Entre quienes sí fueron electos** | Intentos documentados hasta su primera elección exitosa. |
| **Reelecciones observadas después de la primera victoria** | Resultados electos posteriores dentro del intervalo documental. |
| **Antecedentes de quienes ganaron un cargo** | Dos distribuciones: cargos ganados previamente y cargos disputados por quienes todavía no habían ganado. |
| **Personas que aportan a cada antecedente** | Selección nominal de segmentos, tarjetas y tablas auditables de los eventos previos. |

**Interacción y lectura:** Cargo, unidad de análisis, población y filtros de trayectoria. Los porcentajes de antecedentes cuentan eventos anteriores; no equivalen a porcentajes de personas. El redondeo visible puede distribuir restos para sumar 100,0 %, y el CSV conserva el valor sin redondear.

Los puentes de carrera muestran origen, destino y resultado agrupados por persona. Las distribuciones horizontales separan cargos ganados antes y cargos disputados sin victoria previa.

<details>
<summary>Capturas · 3</summary>

![Casos nominales y resultados de candidaturas](assets/screenshots/25-19-casos-nominales-y-resultados-de-candidaturas.webp)

![Puentes de carrera entre Diputación y Presidencia](assets/screenshots/26-19-puentes-de-carrera-entre-diputacion-y-presidencia.webp)

![Cargos ganados antes de resultar electo en Presidencia](assets/screenshots/27-19-cargos-ganados-antes-de-resultar-electo-en-presidencia.webp)

</details>

### 20 · Explorador de datos

El Explorador es el espacio de consulta y extracción del Atlas. Sirve para obtener los registros detrás de un indicador, preparar una tabla propia y llevar el resultado a una gráfica. Tiene dos entradas que trabajan con conjuntos distintos.

| Entrada | Qué resuelve | Qué entrega |
| --- | --- | --- |
| **Centro de datos** | Consultas sin código sobre participación y escrutinio, votos por partido y territorio, primeros lugares, distancia entre elecciones y candidaturas. | Registros, resumen por dimensión o cruce de filas y columnas. Descarga la selección en CSV o JSON. |
| **Catálogo y consola** | Acceso a hojas de los nueve Excel y a tablas derivadas, con nombres de columnas, archivo, hoja y cantidad de registros. | Consultas SQLite, DataFrames de pandas, salidas de texto y gráficas que se pueden abrir en el Visualizador. |

#### Consultar y descargar sin programar

1. Elige la base y delimita **Elección**, **Arena**, **Escala territorial** y búsqueda. Los campos disponibles dependen del conjunto.
2. En **Consulta de registros**, examina las filas filtradas. Con **Resumen por dimensión**, elige cómo agrupar y qué medida resumir. Con **Cruce de filas y columnas**, selecciona los ejes de la tabla, la medida y su función. Las funciones incluyen suma, promedio, mínimo y máximo.
3. Marca las columnas de exportación y descarga CSV o JSON. La tabla muestra una vista previa. Los archivos contienen la selección producida por la operación. En el cruce se conserva hasta un máximo de 80 categorías de columna, ordenadas por nombre, y una combinación sin observación queda vacía.

Por ejemplo, para comparar escrutinios elige **Participación y escrutinio territorial**, **Diputaciones** y **Provincia**. Usa **Consulta de registros** si vas a recalcular tasas con sus numeradores y denominadores. Sumar filas nacionales, provinciales y cantonales mezclaría niveles de agregación.

#### Consultar el catálogo y reproducir una extracción

En el catálogo, filtra por familia o texto, elige una tabla y abre su diccionario. Las hojas documentales conservan la referencia `fila_excel`; las matrices anuales preservan la posición original de sus columnas. `catalogo_atlas` lista procedencia, hoja, notas y cantidad de filas. `columnas_atlas` relaciona el nombre consultable con su encabezado de origen. Usa `metricas`, `votos` y `escanos` para las tablas derivadas, y `pres_resultados` o `leg_resultados` para las hojas normalizadas de resultados.

La consola SQL corre SQLite en el navegador. Admite `SELECT`, `WITH` y `EXPLAIN`. Su CSV reproduce la salida de consola, limitada a 1 000 filas y 100 columnas. Esta consulta obtiene la serie nacional de abstencionismo de primera ronda:

```sql
SELECT anio, abstencion_pct
FROM metricas
WHERE provincia = 'Nacional'
  AND arena = 'Presidencial'
  AND ronda = 1
ORDER BY anio;
```

**Python** carga pandas mediante Pyodide en el primer uso. Usa `tabla(nombre, limite=None)` para leer una tabla, `columnas(nombre)` para ver su esquema, `sql(consulta, parametros=None)` para devolver un DataFrame o `%%sql` al inicio de una celda para enviar la consulta a SQLite. `graficar(df, x, y, tipo, titulo)` admite línea, barras y puntos. **Reiniciar sesión** restablece el entorno del lenguaje activo.

**Construir una tabla con Python** genera código editable. Puedes seleccionar campos de un conjunto, unir tablas por claves comunes o apilar tablas con las mismas columnas. La unión conserva coincidencias, descarta claves incompletas y detiene una combinación que multiplicaría una clave presente varias veces en ambos lados. El apilado agrega `tabla_origen_atlas`. Para descargar el DataFrame completo dentro de los límites de la herramienta, usa `descargar_csv(df, "consulta.csv")`.

La consola presenta el código ejecutado y las tablas identificadas. **Graficar en el visualizador** transfiere el resultado a la sección 21. El ZIP de los nueve Excel de consulta pública se descarga desde el centro de datos del Atlas en Pages.

<details>
<summary>Capturas · 3</summary>

![Consola Python y resultados tabulares](assets/screenshots/28-20-consola-python-y-resultados-tabulares.webp)

![Consulta personalizada y columnas de exportación](assets/screenshots/29-20-consulta-personalizada-y-columnas-de-exportacion.webp)

![Serie de abstencionismo construida en la consola](assets/screenshots/30-20-serie-de-abstencionismo-construida-en-la-consola.webp)

</details>

### 21 · Visualizador de datos

Cruzar los conjuntos integrados y explorar relaciones estadísticas con observaciones y denominadores inspeccionables.

| Figura, vista o función | Qué permite analizar |
|---|---|
| **Dispersión y ajuste lineal** | Relación entre dos variables, recta OLS y resúmenes de observaciones completas, Pearson, Spearman, pendiente y R². |
| **Distribuciones por provincia** | Diagramas de caja con observaciones, mediana y cuartiles para comparar la dispersión provincial. |
| **Tendencia de variables** | Mediana y cuartiles territoriales por elección; lectura descriptiva sin ponderación automática. |
| **Matriz de correlaciones** | Comparación multivariable con los pares completos disponibles y su número de observaciones. |
| **Componentes principales** | Proyección de casos completos, proporción de varianza y cargas de las variables seleccionadas. |
| **Agrupamiento exploratorio** | Clasificación de observaciones mediante variables estandarizadas y agrupamiento reproducible. |
| **Cruce de categorías** | Tabla/matriz de contingencia y asociación mediante V de Cramér cuando es calculable. |
| **Diccionario y lectura del cruce** | Definiciones de variables, unidades de observación y advertencias específicas del análisis. |
| **Exportación del análisis** | Registros usados y representación gráfica del cruce seleccionado. |

**Interacción y lectura:** Universo, arena, nivel territorial, tarea, variables X/Y, color de puntos y variables múltiples según método. Se requieren casos completos y variación suficiente. Los resultados son exploratorios: correlación, regresión, componentes y grupos no establecen causalidad ni parentesco.

**Resultados del Explorador.** Esta vista recibe una tabla o una gráfica producida en consola. El eje X se elige entre las columnas recibidas y el eje Y entre las numéricas. Puedes cambiar entre barras, línea y dispersión, guardar PNG y volver a la consulta original. Esta gráfica representa la salida transferida. Para calcular indicadores sobre otro universo, usa **Exploración y contraste de datos**, que tiene sus propios filtros y métodos.

<details>
<summary>Capturas · 3</summary>

![Configuración de una gráfica a partir de la consola](assets/screenshots/31-21-configuracion-de-una-grafica-a-partir-de-la-consola.webp)

![Dispersión territorial y ajuste lineal](assets/screenshots/32-21-dispersion-territorial-y-ajuste-lineal.webp)

![Análisis de componentes principales](assets/screenshots/33-21-analisis-de-componentes-principales.webp)

</details>

### 22 · Metodología y fuentes

Hacer explícitos el alcance, las unidades de análisis, las fórmulas y las cautelas del producto.

| Figura, vista o función | Qué permite analizar |
|---|---|
| **Cobertura documental** | Elecciones, provincias, unidades territoriales y rondas incluidas. |
| **Autoría y contexto** | Proyecto académico de Práctica Profesional IFED–TSE y autoría del desarrollo. |
| **Definiciones y fórmulas** | Participación, abstención, voto no válido, NEP, brechas, representación y otros indicadores usados. |
| **Identidades nominales** | Límites de la normalización de personas y partidos; los homónimos no se resuelven por suposición. |
| **Fuentes y extensiones documentales** | Catálogo de bases, derivados y alcance de los vínculos. |
| **Guía de controles y descargas** | Interpretación de filtros, años, territorio, detalle y exportaciones. |
| **Glosario metodológico** | Diferencias entre cobertura electoral, escala jurídica, categorías de participación y resultados. |

**Interacción y lectura:** Lectura de notas, tablas y vínculos. La aplicación complementa la consulta de las fuentes institucionales y conserva los faltantes y restricciones de cobertura.

<details>
<summary>Capturas · 1</summary>

![Metodología, fórmulas y fuentes](assets/screenshots/34-22-metodologia-formulas-y-fuentes.webp)

</details>

## Definiciones y lectura responsable

### Unidades que deben distinguirse

| Unidad | Significado |
|---|---|
| Persona nominal | Identidad conciliada a partir de nombres y campos documentales; no equivale necesariamente a identidad civil comprobada. |
| Candidatura | Registro de una postulación concreta; una persona puede tener varias, incluso en una elección. |
| Persona–elección | Presencia de una identidad en un proceso; se usa cuando la pregunta requiere evitar contar varios cargos como personas diferentes. |
| Resultado electo | Evento de elección de un cargo; una persona puede aportar varios resultados históricos. |
| Transición | Paso entre participaciones consecutivas documentadas; una misma persona puede aportar más de un paso. |
| Primer lugar territorial | Partido con más votos en un territorio y elección. Acumular victorias no equivale a contar territorios históricos únicos. |
| Cobertura legislativa | Número de provincias con participación/listas observadas; no certifica la escala legal de inscripción de un partido. |

### Indicadores

| Indicador | Cálculo o criterio |
|---|---|
| Abstencionismo | Abstenciones / padrón × 100. |
| Participación | Complemento del abstencionismo cuando se usa el mismo padrón y definición de asistencia. |
| Voto blanco o nulo | Votos de esa categoría / emitidos × 100. |
| Votos válidos relativos | Válidos / emitidos × 100 cuando la vista pregunta por la composición del escrutinio. |
| Porcentaje de un partido | Votos del partido / votos válidos de la misma arena, elección y territorio × 100. |
| NEP | Inverso de la suma de los cuadrados de las proporciones partidarias; se distingue voto de escaños. |
| Gallagher | Raíz cuadrada de la mitad de la suma de diferencias cuadradas entre porcentajes de votos y escaños. |
| Brecha entre arenas | Porcentaje presidencial menos legislativo del mismo partido, en puntos porcentuales. |
| Distancia agregada entre arenas | Mitad de la suma de diferencias absolutas entre las proporciones de voto de ambas distribuciones; expresada en puntos porcentuales. |
| Brecha territorial de representación | Porcentaje provincial de escaños menos porcentaje provincial del padrón, cuando la vista usa puntos porcentuales. El índice relativo del mapa identifica su propio cociente. |
| Dominio territorial | Unidades con primer lugar del partido / unidades observadas en la provincia y elección × 100. |
| Fortaleza local | Cuota local del partido menos su cuota nacional en la misma arena y elección. |
| Tasa de elección | Resultados electos / candidaturas del grupo correspondiente × 100. |
| Correlación y ajuste | Pearson, Spearman y OLS descriptivos sobre observaciones completas; no pruebas causales. |

La tasa nacional se obtiene de totales compatibles; no es el promedio simple de las tasas provinciales. La cobertura cantonal y distrital cambia con el tiempo: las matrices utilizan denominadores de cada proceso. Los empates no se adjudican por conveniencia a un partido. **Cero**, **sin dato** y **no aplicable** son estados distintos.

La conciliación nominal conserva las grafías de origen y sus decisiones auditables. Una forma de un nombre puede vincularse a una forma más extensa solo bajo condiciones documentales y unicidad; los casos ambiguos no se resuelven arbitrariamente. Compartir apellidos constituye una pista de exploración, no prueba de parentesco. Compartir denominación partidaria no prueba continuidad jurídica. Los resultados electorales agregados no permiten identificar el voto individual ni inferir transferencias personales entre arenas.

La normalización conserva controles específicos de las fuentes. Por ejemplo, en el registro legislativo de 1974 se distingue el total reportado en la fuente del emitido analítico construido como válidos + blancos + nulos. Las notas de cobertura y los registros de conciliación deben acompañar cualquier reutilización publicable. Las series de recurrencia y éxito describen la historia **observada**: una primera aparición en estas bases no demuestra que sea la primera experiencia política de la persona.


## Reproducción local y publicación

Instala Python 3.11 o 3.12. Desde la raíz del proyecto:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m jupyterlab Atlas_Electoral_Generador.ipynb
```

Ejecuta las celdas en orden con los nueve libros y `recursos/`. La base legislativa de candidaturas para consulta se recupera del [ZIP público](https://juaniflls.github.io/atlas-electoral-costa-rica/salidas/Atlas_Bases_Electorales_Publicas.zip). Para reproducir el corte publicado, comprueba las fuentes y la conciliación nominal según el [manual técnico](docs/MANUAL_TECNICO.md#regeneración-local). El cuaderno escribe `index.html` en la raíz y los derivados bajo `salidas/`. Consulta la aplicación por HTTP al comprobar la vista dividida y las descargas. Los datos principales, Plotly y SQL están incorporados. El primer uso de Python en el Explorador carga Pyodide y pandas por internet.

| Ruta | Función |
| --- | --- |
| `Atlas_Electoral_Generador.ipynb` | Integración y generación reproducible |
| `recursos/` | Pipeline, plantillas, scripts, estilos, geometría y divisas |
| `salidas/` | Derivados analíticos, controles y materiales de trabajo |
| `publicacion/Atlas_Bases_Electorales_Publicas.zip` | Paquete de consulta preparado para la descarga en Pages |
| `scripts/preparar_pages.py` | Valida y aísla los archivos autorizados para servir |
| `.github/workflows/pages.yml` | Comprueba y publica el sitio estático con GitHub Actions |
| `assets/screenshots/` | 37 capturas originales WebP y catálogo de nombres |
| `assets/branding/` | Portada compuesta con Pillow a partir de capturas reales |
| `docs/MANUAL_TECNICO.md` | Arquitectura, contratos, operación, mantenimiento y diagnóstico |

GitHub Pages sirve una copia preparada del HTML y el ZIP público de consulta. El flujo usa el HTML versionado directamente. Véase el [manual técnico](docs/MANUAL_TECNICO.md#publicación-y-recuperación) para activar la fuente **GitHub Actions**, validar la salida y recuperar una publicación.

## Descargas

Las visualizaciones que lo admiten ofrecen PNG, SVG o CSV. Las tablas y la consola permiten descargar los datos de la consulta activa. Confirma el rango, el ámbito, la arena, la unidad de observación y el denominador antes de reutilizar una cifra. El catálogo de capturas registra los nombres recibidos y su ruta reproducible.

## Licencia y cita

Consulta [LICENSE](LICENSE), [NOTICE.md](NOTICE.md) y [CITATION.cff](CITATION.cff). Las bases y recursos de terceros conservan su procedencia y condiciones. Cita las fuentes primarias junto con el software cuando se utilicen resultados electorales.

Garbanzo Fallas, J. I. (2026). *Atlas Electoral de Costa Rica: 1953–2026* (Versión 1.0.0) [Software]. GitHub. https://github.com/juaniflls/atlas-electoral-costa-rica
