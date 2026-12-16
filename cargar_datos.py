import sqlite3
from crear_bd import crear_base_datos

NOMBRE_BD = "chatbot.db"

# Crear la base de datos y las tablas
crear_base_datos()

conexion = sqlite3.connect(NOMBRE_BD)
cursor = conexion.cursor()

# ============================================================
# FUNCIÓN PARA INSERTAR LOS DATOS
# ============================================================

def insertar_tramite(categoria, carrera, pregunta, respuesta, palabras_clave):

    cursor.execute("""
        INSERT INTO tramites
        (categoria, carrera, pregunta, respuesta, palabras_clave)
        VALUES (?, ?, ?, ?, ?)
    """, (
        categoria,
        carrera,
        pregunta,
        respuesta,
        palabras_clave
    ))


# ============================================================
# LIMPIAR INFORMACIÓN ANTERIOR
# ============================================================

cursor.execute("DELETE FROM tramites")


# =========================================================
# SERVICIO SOCIAL
# =========================================================

servicio_social = [

(
"Servicio Social",
"TODAS",
"requisitos servicio social",

"""Para realizar el Servicio Social se debe:

• Tener el 50% de los créditos obtenidos.

• Cubrir 480 horas en un periodo de 6 meses y no mayor a 2 años.

• Realizarlo en los sectores social, público o gubernamental.

• Tomar la plática de inducción correspondiente. Se recomienda consultar directamente con el área responsable de Servicio Social para obtener orientación específica sobre el caso.""",

"servicio social requisitos requisitos servicio social creditos 50 horas 480 seis meses dos años sectores social publico gubernamental induccion"
),


(
"Servicio Social",
"TODAS",
"documentos servicio social",

"""Los documentos indicados para Servicio Social son:

• Formato 1 de registro.

• Formato 2, carta de aceptación y presentación.

• Trayectoria académica, solicitada en Servicios Escolares.

• Constancia de vigencia de derechos del IMSS.""",

"servicio social documentos documento formato registro carta aceptación presentación trayectoria academica académica escolares constancia vigencia derechos IMSS seguro"

),


(
"Servicio Social",
"TODAS",
"horas servicio social",

"""El Servicio Social contempla 480 horas.

El periodo indicado es de 6 meses y no mayor a 2 años.

Los informes contemplan:

• Primer informe: 240 horas.

• Segundo informe: 240 horas.""",

"servicio social horas 480 240 primer segundo periodo meses 6 seis informes reportes"

),

(
"Servicio Social",
"TODAS",
"informes servicio social",

"""Los informes se realizan trimestralmente.

Se contemplan 2 informes:

• Primer informe: 240 horas.

• Segundo informe: 240 horas.

En total se deben reportar 480 horas.""",

"servicio social informes informe trimestral primer segundo 240 480 horas reportes"
),


(
"Servicio Social",
"TODAS",
"finalizacion servicio social",

"""Para la finalización del Servicio Social se indican:

• Formato 4: carta de término firmada y sellada.

• Formato 5: evaluación del prestador por parte de la institución receptora (Descargar a través de la página de la UAEMéx).

• 4 fotografías de acuerdo con las especificaciones indicadas.

• Comprobante de pago del certificado.""",

"servicio social finalizacion finalización termino término finalizar formato 4 formato 5 carta evaluación evaluacion fotografias fotografías pago certificado"
),

(
"Servicio Social",
"TODAS",
"reglamento servicio social",

"""Puedes consultar el Reglamento del Servicio Social de la UAEMéx en el siguiente enlace:

https://sevepe.uaemex.mx/images/PDF/reglamento-ss.pdf""",

"reglamento servicio social normatividad normativa reglas disposiciones documento pdf"
),


(
"Servicio Social",
"TODAS",
"horario servicio social",

"""El horario de atención indicado para Servicio Social es:

Lunes a viernes de 9:00 a 15:00 horas.

Responsable indicada en el material:

Lic. Adriana Angélica Cruz Contreras.""",

"servicio social horario horarios atienden atención encargado encargada responsable quien quién contacto adriana"
)

]

# =========================================================
# PRÁCTICAS PROFESIONALES
# =========================================================

practicas = [

(
"Prácticas Profesionales",
"TODAS",
"paquete 1 practicas profesionales",

"""PAQUETE 1 — AL INICIAR LAS PRÁCTICAS PROFESIONALES

La documentación se entrega al Departamento de Prácticas
Profesionales del CU UAEM Nezahualcóyotl.

Entre la documentación indicada se encuentra:

• Carta de Presentación. (Formato 1 del Sistema SUPEP).

• Carta compromiso. Debidamente sellados y firmados por tosos los involucrados. (Formato 2 del Sistema SUPEP).

• Carta de aceptación. (Expedida por la Unidad Receptora en hoja membretada con sello y firma. Dirigida al Jefe del departamento de prácticas profesionales del CU UAEM Nezahualcóyotl).

• Trayectoria académica (Actualizada) para comprobar el 70%
  de avance de créditos.

• Constancia de vigencia de derechos IMSS (Actualizada) del Seguro Facultativo de la UAEM.""",

"practicas prácticas profesionales paquete 1 iniciar inicio documentos documentación carta presentación formato 1 SUPEP compromiso formato 2 aceptación unidad receptora trayectoria académica avance creditos créditos 70 IMSS seguro"
),


(
"Prácticas Profesionales",
"TODAS",
"paquete 2 practicas profesionales",

"""PAQUETE 2 — A LA MITAD DE LAS PRÁCTICAS PROFESIONALES

Se entrega documentación correspondiente a la mitad
del periodo de prácticas.

Se incluyen:

• Imforme parcial. (Formato 3 del Sistema SUPEP). Sello y firma por la Unidad receptora + Docente revisor (Firma) + Jefe del departamento de Prácticas (Sello y firma).

• Evalución del practicante. (Formato 4 del Sistema SUPEP).

• 6 Primeros reportes quincenales. (2 cuartillas por reporte quincenal,formato libre en Word; Revisado, validado y firmado por tu docente revisor).

• Curriculum Vitae del Sistema universitario de Empleo. (Impresion del Curriculum que arroja la página)""",

"practicas prácticas profesionales paquete 2 mitad mitad periodo documentos informe parcial formato 3 evaluación evaluacion formato 4 reportes quincenales seis 6 Word docente revisor curriculum currículum empleo"
),


(
"Prácticas Profesionales",
"TODAS",
"paquete 3 practicas profesionales",

"""PAQUETE 3 — AL FINALIZAR LAS PRÁCTICAS PROFESIONALES

Se indica entregar:

• Informe final. (Formato 5 del Sistema SUPEP).

• Reportes quincenales del 7 al 12. (2 cuartillas por Reporte quincenal, formato libre en Word, revisado, validado y firmado por tu docente revisor).

• Carta de término. (Expedida por la unidad receptora en hoja membretada con sello y firma, dirigida al Jefe del departamento de prácticas profesionales del CU UAEM Nezahualcóyotl).

• Evaluación de la Unidad Receptora. (Formato 6 del sistema SUPEP).

• Memoria en Extenso.(Realizar en un nuevo archivo de Word, acomodando todos los reportes quincenales, revisado y firmado por tu docente revisor).

La documentación se entrega al Departamento de
Prácticas Profesionales del CU UAEM Nezahualcóyotl.""",

"practicas prácticas profesionales paquete 3 finalizar final documentos informe final formato 5 reportes 7 12 carta termino término unidad receptora evaluación formato 6 memoria extenso Word SUPEP"
),


(
"Prácticas Profesionales",
"TODAS",
"reportes quincenales practicas",

"""Los reportes quincenales contemplan 12 reportes:

1. Situación inicial de la Unidad Receptora.

2. Planteamiento del problema inicial de la Unidad Receptora.

3. Objetivos generales y particulares.

4. Análisis de al menos 2 asignaturas.

5. Análisis de al menos 2 asignaturas.

6. Análisis de al menos 2 asignaturas.

7. Listado de actividades.

8. Metodología y estrategias de intervención.

9. Resultados obtenidos.

10. Conclusiones y bibliografía.

11. Observaciones del prestador y narración de la experiencia vivida.

12. Resumen ejecutivo de todas las actividades realizadas.""",

"practicas prácticas profesionales reportes reporte quincenales quincenal 12 doce situación inicial planteamiento problema objetivos asignaturas actividades metodologia metodología estrategias resultados conclusiones bibliografia bibliografía observaciones experiencia resumen ejecutivo"
),


(
"Prácticas Profesionales",
"TODAS",
"memoria en extenso practicas",

"""La Memoria en Extenso debe elaborarse en formato Word
e integrar la documentación y los reportes correspondientes.

El material indica integrar información como:

• Portada con los siguientes datos /Titulo/Datos institución/Carrera/Alumno/Lugar y fecha/Deberá de venir firmada por el docente revisor.

• Copia de la Carta de termino con sello y firma Unidad Receptora

• Titulo + Índice (Paginación en el presente formato).

• Resumen ejecutivo/Reporte quincenal 12.

• Descripción y contexto de la Unidad Receptora/Reportes quincenales 1 y 2.

• Objetivos, incluyendo los de la Memoria/Reporte quincenal 3.

• Metodología y estrategias de intervención/Reporte quincenal 8.

• Análisis de las 6 Unidades de aprendizajes, incluyendo anális de alances logrados y elementos concluyentes/Reportes quincenales 4,5,6 y 9.

• Narración y descripción de la experiencia vivida/Reporte quincenal 11.

• Referencias o fuentes de información/Reporte quincenal 10.

• Lista de actividades/Reporte quincenal 7.""",

"practicas prácticas profesionales memoria memoria en extenso Word portada titulo título indice índice resumen ejecutivo reportes contexto objetivos metodologia metodología intervención unidades aprendizaje análisis alcances experiencia referencias fuentes actividades"
),

(
"Prácticas Profesionales",
"TODAS",
"horario practicas profesionales",

"""El horario de atención de Prácticas Profesionales es:

11:00 a 16:00 horas.

Responsable: Emmanuel Esqueda.""",

"practicas prácticas profesionales horario horarios atienden atención hora horas emmanuel"
),

(
"Prácticas Profesionales",
"TODAS",
"reglamento practicas profesionales",

"""Puedes consultar el Reglamento de Prácticas Profesionales de la UAEMéx en el siguiente enlace:

https://sevepe.uaemex.mx/images/PDF/reglamento-pp.pdf""",

"reglamento practicas profesionales normatividad normativa reglas disposiciones documento pdf"
),

(
"Prácticas Profesionales",
"TODAS",
 "formatos practicas profesionales",

"""Para consultar los formatos y realizar el proceso de Prácticas Profesionales puedes ingresar al sistema oficial:

https://practicasprofesionales.uaemex.mx/login""",

"formatos formato descargar descarga documentos practicas profesionales sistema plataforma"
),

(
"Prácticas Profesionales",
"TODAS",
"facebook practicas profesionales",

"""El medio de contacto indicado para Prácticas Profesionales es:

Facebook: Emmanuel Esqueda.""",

"practicas prácticas profesionales facebook contacto emmanuel esqueda red social"
),

(
"Prácticas Profesionales",
"TODAS",
"responsable practicas profesionales",

"""La persona indicada como responsable de atención de Prácticas Profesionales es:

Emmanuel Esqueda.

Horario de atención: 11:00 a 16:00 horas.

Facebook: Emmanuel Esqueda.""",

"practicas prácticas profesionales responsable encargado encargado quién quien emmanuel esqueda"
)

]


# =========================================================
# TITULACIÓN
# =========================================================

titulacion = [

(
"Titulación",
"TODAS",
"modalidades titulacion",

"""Las modalidades de titulación contempladas en la
información proporcionada incluyen:

• Aprovechamiento académico.

• Créditos en Estudios Avanzados.

• Artículo especializado.

• Memoria de experiencia laboral.

• Tesis.

• Tesina.

• Ensayo.

• EGEL-T CENEVAL.



La modalidad EGEL-T CENEVAL tiene una condición particular:
aplica únicamente para la Licenciatura en Comercio Internacional.""",

"titulacion titulación modalidades modalidad aprovechamiento académico creditos créditos estudios avanzados articulo artículo especializado memoria experiencia laboral tesis tesina ensayo reporte aplicación conocimientos autoempleo residencia investigación EGEL-T CENEVAL comercio internacional"
  
),


(
"Titulación",
"Licenciatura en Comercio Internacional",
"egel-t ceneval",

"""La modalidad EGEL-T CENEVAL sí aplica para la
Licenciatura en Comercio Internacional.

La documentación indicada incluye, entre otros:

• Oficio de autorización para continuar con el trámite de titulción.

• Original y copia del certificado de bachillerato (reducción a carta por ambos lados, COMPLETO Y LEGIBLE).

• Constancia de autenticación del bachillerato, expedida por la intitución donde cursaste el bachillerato, si fue en un plantel UAEM  no se requiere constancia. (La contancia debe dirigirse al Dr, Carlos Anaya Hernámdez, director del CU UAEM Nezahualcóyotl, e indicar al inicio y término de los estudios, así como el promedio, y mencionar que el certificado es auténtico).

• Original y copia del certificado de Servicio Social.

• Original y copia de constancia de Prácticas Profesionales.

• Original y copia del certificado de estudios profesionales (reducción a tamaño carta, COMPLETA Y LEGIBLE).

• Original y copia del acta de nacimiento (reducción a tamaño carta, COMPLETA Y LEGIBLE).

• Original y copia de los resultados de CENEVAL (por ambos lados) con puntaje satisfactorio o sobresaliente.

• CURP actualizada.

También se solicita documentación escaneada en PDF de acuerdo
con las indicaciones del área de Titulación.""",

"egel egel-t CENEVAL ceneval titulación titulacion comercio internacional examen resultados puntaje satisfactorio sobresaliente documentos bachillerato autenticacion autenticación servicio social practicas prácticas profesionales certificado acta CURP"
),


(
"Titulación",
"TODAS",
"creditos estudios avanzados",

"""Para la modalidad de Créditos en Estudios Avanzados,
el material indica documentación como:

•  Original y copia del certificado de bachillerato (reducción a carta por ambos lados, COMPLETO Y LEGIBLE)

• Constancia de autenticación del bachillerato, expedida por la institución donde cursó los estudios de bachillerato, si fue en un plantel UAEM no requiere constancia. (La constancia deberá indicar promedio, e inicio y término de los estudios de bachillerato, irá dirigida al Dr. Carlos Anaya Hernández, director de este Centro Universitario).

• Original y copia del certificado de Servicio Social.

• Original y copia de constancia de Prácticas Profesionales.

• Original y copia del certificado de estudios profesionales (reducción a carta por ambos lados, COMPLETO Y LEGIBLE).

• Original y copia del acta de nacimiento (reducción a carta, COMPLETA Y LEGIBLE).

• Presentar la carta de aceptación a los estudios avanzados o comprobante de inscripción.

• Plan de estudios oficial que avale los cursos, actividades, con el valor curricular correspondiste.

• Certificar el 100% de créditos para estudios de Diplomado Superior y Especialidad (Diploma o Título de especialidad), o 75% para los estudios de Maestría o Doctorado Integral (Certificado parcial que acredite el 75% de créditos). Mismos que deberán contar con el Registro ante la Dirección General de Profesiones de la SEP o REVOE.

​• Impresión de la Clave Única de Registro de Población (CURP): https://www.gob.mx/curp/ (deberá estar actualizada y coincidir con el nombre asentado en el acta de nacimiento).""",

"titulacion titulación creditos créditos estudios avanzados diplomado especialidad maestria maestría doctorado 100 75 porcentaje certificado bachillerato autenticacion autenticación servicio social practicas prácticas profesionales acta nacimiento CURP REVOE SEP"
),


(
"Titulación",
"TODAS",
"articulo especializado",

"""Para la modalidad de Artículo Especializado se indican:

• Original y copia del certificado de bachillerato (reducción a carta por ambos lados, COMPLETO Y LEGIBLE)

• Constancia de autenticación del bachillerato, expedida por la institución donde cursó los estudios de bachillerato, si fue en un plantel UAEM no requiere constancia. (La constancia deberá indicar promedio, e inicio y término de los estudios de bachillerato, irá dirigida al Dr. Carlos Anaya Hernández, director de este Centro Universitario).

• Original y copia del certificado de estudios profesionales (reducción a carta por ambos lados, COMPLETO Y LEGIBLE).

• Original y copia del certificado de Servicio Social.

• Original y copia de constancia de Prácticas Profesionales.

• Original y copia acta de nacimiento (reducción a carta por ambos lados, COMPLETO Y LEGIBLE).

• Impresión de la Clave Única de Registro de Población (CURP): https://www.gob.mx/curp/ (deberá estar actualizada y coincidir con el nombre asentado en el acta de nacimiento)

• Carta de aceptación del artículo expedida por la revista indicada.

También se solicita documentación digitalizada en PDF
de acuerdo con las indicaciones del Departamento de Titulación.""",

"titulacion titulación articulo artículo especializado documentos certificado bachillerato estudios profesionales servicio social practicas prácticas profesionales acta nacimiento CURP carta aceptación revista PDF"
),


(
"Titulación",
"TODAS",
"memoria experiencia laboral",

"""Para la modalidad de Memoria de Experiencia Laboral
se indican, entre otros:

• Original y copia del certificado de bachillerato (reducción a carta por ambos lados, COMPLETO Y LEGIBLE).

• Constancia de autenticación del bachillerato, expedida por la institución donde cursó los estudios de bachillerato, si fue en un plantel UAEM no requiere constancia. (La constancia deberá indicar promedio, e inicio y término de los estudios de bachillerato, irá dirigida al Dr. Carlos Anaya Hernández, director de este Centro Universitario).

• Original y copia del certificado de servicio social.

• Original y copia de constancia de prácticas profesionales.

• Original y copia del certificado de estudios profesionales (reducción a carta por ambos lados, COMPLETO Y LEGIBLE).

• Original y copia del acta de nacimiento (reducción a carta, COMPLETA Y LEGIBLE).

• Impresión de la Clave Única de Registro de Población (CURP): https://www.gob.mx/curp/ (deberá estar actualizada y coincidir con el nombre asentado en el acta de nacimiento).

• Cinco ejemplares del trabajo en formato digital PDF, 1 en CD empastado, y 4 grabados en memoria USB en formato PDF, cada memoria deberá tener la portada correspondiente.

• Resumen del trabajo escrito (con extensión no mayor a 2 cuartillas).

• Llenar y entregar la Carta de autorización para la incorporación de objetos digitales en el Repositorio Institucional de la Universidad Autónoma del Estado de México, la cual deberá ser llenada con apoyo de su asesor.""",

"titulacion titulación memoria experiencia laboral trabajo documentos bachillerato servicio social practicas prácticas profesionales certificado acta CURP PDF CD USB resumen cuartillas carta autorización repositorio asesor"
),


(
"Titulación",
"TODAS",
"tesis tesina ensayo reporte",

"""Para las modalidades de Tesis, Reporte de Aplicación
de Conocimientos, Tesina o Ensayo se indican documentos como:

• Oficio de liberación para continuar con el trámite de titulación.

• Solicitud dirigida al Subdirector Académico.

• Original y copia del certificado de bachillerato (reducción a carta por ambos lados, COMPLETO Y LEGIBLE).

• Constancia de autenticación del bachillerato, expedida por la institución donde cursó los estudios de bachillerato, si fue en un plantel UAEM no requiere constancia. (La constancia deberá indicar promedio, e inicio y término de los estudios de bachillerato, irá dirigida al Dr. Carlos Anaya Hernández, director de este Centro Universitario).

• Original y copia del certificado de servicio social.

• Original y copia de constancia de prácticas profesionales.

• Original y copia del certificado de estudios profesionales (reducción a carta por ambos lados, COMPLETO Y LEGIBLE).

• Original y copia del acta de nacimiento (reducción a carta, COMPLETA Y LEGIBLE).

• Impresión de la Clave Única de Registro de Población (CURP): https://www.gob.mx/curp/ (deberá estar actualizada y coincidir con el nombre asentado en el acta de nacimiento).

• Cinco ejemplares del trabajo en formato digital PDF, 1 en CD empastado, y 4 grabados en memoria USB en formato PDF, cada memoria deberá tener la portada correspondiente.

• Resumen del trabajo escrito (con extensión no mayor a 2 cuartillas).

• Carta de autorización para la incorporación de objetos digitales en el Repositorio Institucional de la Universidad Autónoma del Estado de México. Debe llenarse y entregarse con apoyo del asesor.

• Hoja de referencia y comprobante de pago original por no adeudo a Dirección Financiera. La referencia se descarga del portal del alumno: https://controlescolar.uaemex.mx/dce/sicde/publico/alumnos/indexLogin.html

• Hoja de referencia y comprobante de pago original por no adeudo a Dirección de Servicios Escolares. La referencia se descarga del portal del alumno: https://controlescolar.uaemex.mx/dce/sicde/publico/alumnos/indexLogin.html

• Hojas de referencia y comprobantes de pago originales
por derecho de examen recepcional y expedición de título.

• Constancias de no adeudo a Biblioteca Central y a la Biblioteca del CU Nezahualcóyotl. Se deben entregar los comprobantes de pago en Biblioteca para que se emitan las constancias.""",

"titulacion titulación evaluación evaluacion profesional tesis tesina ensayo reporte aplicación conocimientos documentación documentacion requisitos oficio liberación liberacion solicitud subdirector académico bachillerato autenticación autenticacion acta nacimiento certificado estudios profesionales servicio social prácticas profesionales CURP empastados CD USB resumen repositorio referencia comprobante pago no adeudo dirección financiera servicios escolares biblioteca examen recepcional expedición título"
),

(
"Titulación",
"TODAS",
"aprovechamiento academico",

"""Para las modalidad Aprovechamiento academico se indican documentos como:

• Original y copia del certificado de bachillerato (reducción a carta por ambos lados, COMPLETO Y LEGIBLE).

• Constancia de autenticación del bachillerato, expedida por la institución donde cursó los estudios de bachillerato, si fue en un plantel UAEM no requiere constancia. (La constancia deberá indicar promedio, e inicio y término de los estudios de bachillerato, irá dirigida al Dr. Carlos Anaya Hernández, director de este Centro Universitario).

• Original y copia del certificado de servicio social.

• Original y copia de constancia de prácticas profesionales.

• Original y copia del certificado de estudios profesionales (reducción a carta por ambos lados, COMPLETO Y LEGIBLE).

• Original y copia del acta de nacimiento (reducción a carta, COMPLETA Y LEGIBLE).

• Impresión de la Clave Única de Registro de Población (CURP): https://www.gob.mx/curp/ (deberá estar actualizada y coincidir con el nombre asentado en el acta de nacimiento).""",

"titulacion titulación aprovechamiento academico académico modalidad documentos bachillerato servicio social practicas prácticas profesionales certificado acta nacimiento CURP"
),

(
"Titulación",
"TODAS",
"documentos generales titulacion",

"""Para el proceso de Titulación se debe enviar al correo
titulacionuaemnezahualcoyotl@gmail.com la documentación escaneada en un solo
archivo PDF, de acuerdo con la modalidad correspondiente.

Para los documentos generales se contempla:

• Certificado de bachillerato.
• Certificado de licenciatura.
• Certificado de Servicio Social.

Para la modalidad de Créditos en Estudios Avanzados se contempla:

• Certificado de bachillerato.
• Constancia de autenticación.
• Acta de nacimiento.
• Certificado total de licenciatura.
• Solicitud dirigida a la Subdirección Académica con firma y sello.
• Carta de aceptación del artículo en la revista arbitraria. (Unicamente esta opción es para la modalidad de Articulo especializado)
• Certificado que ampare el 100% del Diplomado Superior,
  o el 75% de Maestría o Doctorado. (Unicamente esta opción es para la modalidad de Créditos en estudios avanzados)
• Formato de datos del interesado (también lo encontrarás al final de este archivo, se
  imprime, se llena a mano, con la letra más clara que tengas, si tu nombre lleva
  acentos, por favor, márcalos muy bien porque, así como lo escribas, saldrá tu título.)  (Unicamente esta opción es para la modalidad de EGEL-T CENEVAL, Aprovechamiento academico y  de Tesis, reporte de aplicación de conocimientos, tesina o ensayo)

Los documentos deberán enviarse escaneados en un solo archivo PDF
y en el orden indicado por el Departamento de Titulación.

Si los documentos contienen información por ambos lados,
se deberán escanear ambos lados.

El archivo deberá guardarse con los datos del estudiante.
Ejemplo:
Hernández Martínez Alfonso Manuel 1570153

Los documentos se envían un día antes de acudir a entregar
la documentación.

También se solicitan:

• Recibo de no adeudo a Dirección Financiera.
• Constancia de no adeudo a Dirección de Control Escolar.
• Constancia de no adeudo a Biblioteca Central.
• Constancia de no adeudo a Biblioteca del CU Nezahualcóyotl.
• Comprobantes de pago por derechos de acto protocolario
  y expedición de título.

FOTOGRAFÍAS:

• Dos fotografías tamaño semitítulo, de frente, en papel mate,
 adheribles, blanco y negro y fondo gris claro.

Para hombres:
• Camisa blanca, corbata y saco oscuro.

Para mujeres:
• Blusa blanca y blazer oscuro.

También se solicitan seis fotografías tamaño óvalo mignon:

• Blanco y negro.
• Papel mate de peso sencillo adheribles.
• Fondo gris claro.
• De frente con retoque.

Para varones:
• Saco y corbata de color claro.

Para mujeres:
• Blazer claro.
• Cabello recogido.
• Rostro descubierto.
• Aretes de preferencia tipo broquel o sin aretes.
• Sin maquillaje o maquillaje muy discreto.

NOTA SOBRE LOS PAGOS:

Los formatos de pago correspondientes a no adeudo de Biblioteca
Central, Biblioteca, Acto Protocolario y Expedición de Título
se autorizan en el Departamento de Titulación una vez que se
cuente con el oficio de liberación o el oficio de autorización
y se haya entregado la documentación.

Los formatos deberán solicitarse durante la semana en que se
realice el pago, debido a que tienen una vigencia de una semana
y vencen cada viernes.

Correo de Titulación:
titulacionuaemnezahualcoyotl@gmail.com""",

"titulacion titulación documentos generales correo PDF archivo escaneado bachillerato licenciatura servicio social estudios avanzados autenticacion autenticación acta nacimiento certificados adeudo financiera control escolar biblioteca pagos fotografías fotos diploma ovalo óvalo mignon protocolo titulo título"
),

(
"Titulación",
"TODAS",
"documentos enviar correo titulacion",

"""Los documentos para Titulación deben enviarse escaneados en un solo archivo PDF al correo:

titulacionuaemnezahualcoyotl@gmail.com

Los documentos deben enviarse en el orden indicado por el
Departamento de Titulación.

Si contienen información por ambos lados, se deben escanear
ambos lados.

El archivo debe guardarse con los datos del estudiante.

Ejemplo:
Hernández Martínez Alfonso Manuel 1570153

Los documentos se envían un día antes de acudir a entregar
la documentación.""",

"titulacion titulación documentos enviar correo email PDF archivo escaneado orden ambos lados datos estudiante nombre matricula matrícula día dia antes mmortegap"
),


(
"Titulación",
"TODAS",
"correo documentos titulacion",

"""El correo indicado para enviar la documentación de Titulación es:

titulacionuaemnezahualcoyotl@gmail.com

Los documentos deben enviarse escaneados en un solo archivo PDF
y de acuerdo con el orden solicitado por el Departamento de
Titulación.

Si contienen información por ambos lados, se deben escanear
ambos lados. Los documentos electrónicos en PDF pueden
integrarse directamente.""",

"titulacion titulación correo documentos email PDF archivo escaneado mmortegap"
),


(
"Titulación",
"TODAS",
"fotografias titulacion",

"""Para Titulación se solicitan:

• Dos fotografías tamaño semitítulo, de frente, en papel mate, blanco y negro, fondo gris claro y adheribles.

• Seis fotografías tamaño óvalo mignon, blanco y negro, papel mate de peso sencillo adheribles, fondo gris claro, de frente con retoque.

Las características de presentación son diferentes para
hombres y mujeres. Deben seguirse las especificaciones
indicadas por el Departamento de Titulación.""",

"titulacion titulación fotografias fotografías fotos diploma ovalo óvalo mignon blanco negro papel mate fondo gris adheribles retoque hombres mujeres blazer saco corbata"
),


(
"Titulación",
"TODAS",
"pagos titulacion",

"""Para Titulación se contemplan pagos relacionados con:

• No adeudo a Biblioteca Central.
• No adeudo a Biblioteca del CU Nezahualcóyotl.
• Acto protocolario.
• Expedición de título.

Los formatos de pago correspondientes se autorizan en el
Departamento de Titulación una vez que se cuente con el oficio
de liberación o el oficio de autorización y se haya entregado
la documentación.

Los formatos deben solicitarse durante la semana en que se
realice el pago, ya que tienen una vigencia de una semana
y vencen cada viernes.""",

"titulacion titulación pagos pago adeudo biblioteca central biblioteca acto protocolario expedicion expedición titulo título oficio liberacion liberación autorización viernes"
),


(
"Titulación",
"TODAS",
"cuando enviar documentos titulacion",

"""Los documentos para Titulación se deben enviar un día antes 
de acudir a entregar la documentación. 
 
El envío se realiza en un solo archivo PDF y debe contener 
los documentos en el orden indicado por el Departamento 
de Titulación.""",

"titulacion titulación cuando cuándo enviar documentos correo PDF archivo un día dia antes documentación"
),

(
"Titulación",
"TODAS",
"costos titulacion",

"""En el material proporcionado aparecen los siguientes costos:

• Constancia de no adeudo a Dirección de Control Escolar: $100.00

• Recibo de no adeudo a Dirección Financiera: $100.00

• Constancia de no adeudo a Biblioteca Central: $100.00

• Constancia de no adeudo a Biblioteca CU Nezahualcóyotl: $100.00

• Acto protocolario (para las modalidades de aprovechamiento academico, créditos en estudios avanzados y EGEL): $230.00

• Derecho de examen recepcional para determinadas modalidades: $3,024.00

• Expedición de Título Profesional: $1,187.00

IMPORTANTE: el material señala que las cuotas están sujetas
a cambios emitidos por la Secretaría de Administración de la UAEM.""",

"titulacion titulación costos costo precios pagos pago 100 230 3024 1187 control escolar financiera biblioteca acto protocolario examen recepcional expedicion expedición titulo título cuotas"
),

(
"Titulación",
"TODAS",
"contacto titulacion",

"""Para comunicarte con el área de Titulación:

• Responsable: Mónica M. Ortega Peach.

• Correo: titulacionuaemnezahualcoyotl@gmail.com.

• Horario: lunes a miércoles de 10:00 a 16:30 horas.

También puedes acudir directamente al Centro Universitario UAEM Nezahualcóyotl.""",

"titulacion titulación contacto contactar responsable encargada encargado quien quién monica mónica correo email horario"
),

(
"Titulación",
"TODAS",
"correo titulacion",

"""El correo de contacto de Titulación es:

titulacionuaemnezahualcoyotl@gmail.com

Responsable: Mónica M. Ortega Peach.""",

"titulacion titulación correo email correo electrónico contacto monica mónica mmortegap"
),

(
"Titulación",
"TODAS",
"horario titulacion",

"""El horario de atención de Titulación es:

Lunes a miércoles de 10:00 a 16:30 horas.

Responsable: Mónica M. Ortega Peach.""",

"titulacion titulación horario horarios atienden atención horas lunes martes miércoles monica mónica"
),

(
"Titulación",
"TODAS",
"responsable titulacion",

"""La persona responsable de atención de Titulación es:

Mónica M. Ortega Peach.

Horario: lunes a miércoles de 10:00 a 16:30 horas.

Correo: titulacionuaemnezahualcoyotl@gmail.com.""",

"titulacion titulación responsable encargada encargado quién quien monica mónica correo horario"
),

]
# ============================================================
# INSERTAR SERVICIO SOCIAL
# ============================================================

for registro in servicio_social:
    insertar_tramite(*registro)


# ============================================================
# INSERTAR PRÁCTICAS PROFESIONALES
# ============================================================

for registro in practicas:
    insertar_tramite(*registro)


# ============================================================
# INSERTAR TITULACIÓN
# ============================================================

for registro in titulacion:
    insertar_tramite(*registro)


# ============================================================
# GUARDAR CAMBIOS
# ============================================================

conexion.commit()


# ============================================================
# MOSTRAR RESULTADO
# ============================================================

cursor.execute("SELECT COUNT(*) FROM tramites")
total = cursor.fetchone()[0]

print("==============================================")
print(" DATOS CARGADOS CORRECTAMENTE")
print("==============================================")
print(f"Total de registros: {total}")
print("Servicio Social, Prácticas Profesionales")
print("y Titulación fueron cargados en la base de datos.")
print("==============================================")


# ============================================================
# CERRAR CONEXIÓN
# ============================================================

conexion.close()