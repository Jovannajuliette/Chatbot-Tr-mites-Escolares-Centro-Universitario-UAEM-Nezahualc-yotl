from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import unicodedata
import re


# ============================================================
# CONFIGURACIÓN DE FLASK
# ============================================================

app = Flask(__name__)

# Clave utilizada para las sesiones
app.secret_key = "chatbot_uaem_neza_2026"


# ============================================================
# CONFIGURACIÓN DE LA BASE DE DATOS
# ============================================================

NOMBRE_BD = "chatbot.db"


def obtener_conexion():
    """
    Crea una conexión con la base de datos SQLite.
    """
    conexion = sqlite3.connect(NOMBRE_BD)
    conexion.row_factory = sqlite3.Row
    return conexion


# ============================================================
# CARRERAS
# ============================================================

CARRERAS = [
    "Licenciatura en Comercio Internacional",
    "Licenciatura en Seguridad Ciudadana",
    "Licenciatura en Educación para la Salud",
    "Ingeniería en Sistemas Inteligentes",
    "Ingeniería en Transporte"
]


# ============================================================
# PALABRAS QUE NO SON IMPORTANTES PARA LA BÚSQUEDA
# ============================================================

PALABRAS_VACIAS = {
    "a", "al", "ante", "bajo", "con", "contra",
    "de", "del", "desde", "durante",
    "el", "la", "los", "las",
    "en", "entre",
    "es", "esta", "este", "esto",
    "para", "por",
    "que", "qué",
    "se", "si", "su", "sus",
    "un", "una", "unos", "unas",
    "y", "o",
    "me", "mi", "mis",
    "puedo", "quiero",
    "como", "cómo",
    "cuando", "cuándo",
    "donde", "dónde",
    "hay",
    "necesito"
}


# ============================================================
# NORMALIZAR TEXTO
# ============================================================

def normalizar_texto(texto):
    """
    Convierte el texto a minúsculas y elimina acentos.
    """

    if not texto:
        return ""

    texto = str(texto).lower()

    texto = unicodedata.normalize(
        "NFD",
        texto
    )

    texto = "".join(
        caracter
        for caracter in texto
        if unicodedata.category(caracter) != "Mn"
    )

    return texto


# ============================================================
# OBTENER PALABRAS IMPORTANTES
# ============================================================

def obtener_palabras_importantes(texto):
    """
    Obtiene las palabras relevantes de una pregunta.
    """

    texto = normalizar_texto(texto)

    palabras = re.findall(
        r"[a-z0-9]+",
        texto
    )

    palabras_importantes = []

    for palabra in palabras:

        if palabra not in PALABRAS_VACIAS:
            palabras_importantes.append(palabra)

    return palabras_importantes


# ============================================================
# IDENTIFICAR EL TRÁMITE
# ============================================================

def obtener_categoria(mensaje):
    """
    Determina si la pregunta pertenece a:
    Servicio Social,
    Prácticas Profesionales
    o Titulación.
    """

    texto = normalizar_texto(mensaje)

    # Servicio Social
    if (
        "servicio social" in texto
        or "servicio" in texto and "social" in texto
    ):
        return "Servicio Social"

    # Prácticas Profesionales
    if (
        "practicas profesionales" in texto
        or "practica profesional" in texto
        or "practicas" in texto
    ):
        return "Prácticas Profesionales"

    # Titulación
    if (
        "titulacion" in texto
        or "titulo" in texto
        or "titularme" in texto
        or "egelt" in texto
        or "egel" in texto
        or "ceneval" in texto
    ):
        return "Titulación"

    return None


# ============================================================
# BUSCAR RESPUESTA
# ============================================================

def buscar_respuesta(mensaje, carrera, tramite_seleccionado=None):
    """
    Busca en la base de datos la respuesta más relacionada
    con la pregunta del estudiante.
    """

    mensaje_normalizado = normalizar_texto(mensaje)

    # --------------------------------------------------------
    # Determinar categoría
    # --------------------------------------------------------

    categoria = tramite_seleccionado

    if not categoria:
        categoria = obtener_categoria(mensaje)

    # --------------------------------------------------------
    # Palabras importantes de la pregunta
    # --------------------------------------------------------

    palabras = obtener_palabras_importantes(mensaje)

    # Se eliminan las palabras generales del nombre del trámite
    # para evitar coincidencias incorrectas.
    palabras = [
        palabra for palabra in palabras
        if palabra not in {
            "servicio",
            "social",
            "practicas",
            "practica",
            "profesionales",
            "profesional",
            "titulacion",
            "titulo",
            "titularme",
            "egel",
            "egelt",
            "ceneval"
        }
    ]

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    # --------------------------------------------------------
    # Obtener registros
    # --------------------------------------------------------

    if categoria:

        cursor.execute("""
            SELECT *
            FROM tramites
            WHERE categoria = ?
            AND (
                carrera = ?
                OR carrera = 'TODAS'
            )
        """, (categoria, carrera))

    else:

        cursor.execute("""
            SELECT *
            FROM tramites
            WHERE carrera = ?
            OR carrera = 'TODAS'
        """, (carrera,))

    registros = cursor.fetchall()

    conexion.close()

    # --------------------------------------------------------
    # Si no existen registros
    # --------------------------------------------------------

    if not registros:

        return respuesta_sin_resultado(categoria)

    # --------------------------------------------------------
    # Regla especial para EGEL-T CENEVAL
    # --------------------------------------------------------

    if (
        "egel" in mensaje_normalizado
        or "ceneval" in mensaje_normalizado
        or "egelt" in mensaje_normalizado
    ):

        if carrera != "Licenciatura en Comercio Internacional":

            return (
                "La modalidad EGEL-T CENEVAL aplica únicamente "
                "para la Licenciatura en Comercio Internacional. "
                "Para las demás carreras puedes consultar las "
                "otras modalidades de Titulación disponibles."
            )

    # --------------------------------------------------------
    # Buscar coincidencia
    # --------------------------------------------------------

    mejor_registro = None
    mejor_puntuacion = 0

    for registro in registros:

        pregunta_bd = normalizar_texto(
            registro["pregunta"]
        )

        palabras_clave_bd = normalizar_texto(
            registro["palabras_clave"] or ""
        )

        puntuacion = 0

        # ----------------------------------------------------
        # Coincidencia de palabras
        # ----------------------------------------------------

        for palabra in palabras:

            if palabra in pregunta_bd:
                puntuacion += 3

            if palabra in palabras_clave_bd:
                puntuacion += 2

        # ----------------------------------------------------
        # Coincidencia directa
        # ----------------------------------------------------

        if mensaje_normalizado == pregunta_bd:
            puntuacion += 10

        # ----------------------------------------------------
        # Guardar mejor resultado
        # ----------------------------------------------------

        if puntuacion > mejor_puntuacion:

            mejor_puntuacion = puntuacion
            mejor_registro = registro

    # --------------------------------------------------------
    # Si encontramos una respuesta
    # --------------------------------------------------------

    if mejor_registro and mejor_puntuacion > 0:

        return mejor_registro["respuesta"]

    # --------------------------------------------------------
    # Si no encontramos coincidencia
    # --------------------------------------------------------

    return respuesta_sin_resultado(categoria)


# ============================================================
# RESPUESTA CUANDO NO SE ENCUENTRA INFORMACIÓN
# ============================================================

def respuesta_sin_resultado(categoria=None):

    if categoria == "Servicio Social":

        return (
            "No encontré información específica sobre esa pregunta "
            "de Servicio Social.\n\n"
            "Puedes acudir con la Lic. Adriana Angélica Cruz Contreras.\n\n"
            "Horario de atención: lunes a viernes de 9:00 a 15:00 horas."
        )

    if categoria == "Prácticas Profesionales":

        return (
            "No encontré información específica sobre esa pregunta "
            "de Prácticas Profesionales.\n\n"
            "Puedes acudir con Emmanuel Esqueda o localizarlo "
            "en Facebook como Emmanuel Esqueda.\n\n"
            "Horario de atención: 11:00 a 16:00 horas."
        )

    if categoria == "Titulación":

        return (
            "No encontré información específica sobre esa pregunta "
            "de Titulación.\n\n"
            "Puedes consultar con Mónica M. Ortega Peach.\n\n"
            "Correo: mmortegap@uaemex.mx\n"
            "Horario: lunes a miércoles de 10:00 a 16:30 horas."
        )

    return (
        "No encontré información relacionada con tu pregunta.\n\n"
        "Puedes seleccionar uno de los trámites disponibles: "
        "Servicio Social, Prácticas Profesionales o Titulación."
    )


# ============================================================
# PÁGINA PRINCIPAL
# ============================================================

@app.route("/")
def inicio():

    if "matricula" in session:
        return redirect(url_for("chat"))

    return redirect(url_for("login"))


# ============================================================
# INICIO DE SESIÓN
# ============================================================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        matricula = request.form.get("matricula", "").strip()
        password = request.form.get("password", "").strip()

        if not matricula or not password:
            return render_template(
                "login.html",
                error="Ingresa tu matrícula y contraseña."
            )

        conexion = obtener_conexion()
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT id, nombre, matricula, carrera, password
            FROM alumnos
            WHERE matricula = ?
        """, (matricula,))

        alumno = cursor.fetchone()
        conexion.close()

        # ----------------------------------------------------
        # Usuario encontrado
        # ----------------------------------------------------

        if alumno and check_password_hash(alumno["password"], password):

            session["id"] = alumno["id"]
            session["nombre"] = alumno["nombre"]
            session["matricula"] = alumno["matricula"]
            session["carrera"] = alumno["carrera"]

            return redirect(url_for("chat"))
        # ----------------------------------------------------
        # Usuario incorrecto
        # ----------------------------------------------------

        return render_template(
            "login.html",
            error="Matrícula o contraseña incorrecta."
        )

    return render_template("login.html")


# ============================================================
# REGISTRO
# ============================================================

@app.route("/registro", methods=["GET", "POST"])
def registro():

    if request.method == "POST":

        nombre = request.form.get("nombre", "").strip()
        matricula = request.form.get("matricula", "").strip()
        carrera = request.form.get("carrera", "").strip()
        password = request.form.get("password", "").strip()

        # ----------------------------------------------------
        # Validar campos
        # ----------------------------------------------------

        if not nombre or not matricula or not carrera or not password:

            return render_template(
                "registro.html",
                error="Todos los campos son obligatorios.",
                carreras=CARRERAS
            )

        # ----------------------------------------------------
        # Validar carrera
        # ----------------------------------------------------

        if carrera not in CARRERAS:

            return render_template(
                "registro.html",
                error="Selecciona una carrera válida.",
                carreras=CARRERAS
            )

        conexion = obtener_conexion()
        cursor = conexion.cursor()

        # ----------------------------------------------------
        # Verificar si la matrícula ya existe
        # ----------------------------------------------------

        cursor.execute("""
            SELECT id
            FROM alumnos
            WHERE matricula = ?
        """, (matricula,))

        alumno_existente = cursor.fetchone()

        if alumno_existente:

            conexion.close()

            return render_template(
                "registro.html",
                error="La matrícula ya está registrada.",
                carreras=CARRERAS
            )

        # ----------------------------------------------------
        # Proteger contraseña mediante hash
        # ----------------------------------------------------

        password_hash = generate_password_hash(password)

        # ----------------------------------------------------
        # Registrar alumno
        # ----------------------------------------------------

        cursor.execute("""
            INSERT INTO alumnos
            (nombre, matricula, carrera, password)
            VALUES (?, ?, ?, ?)
        """, (
            nombre,
            matricula,
            carrera,
            password_hash
        ))

        conexion.commit()
        conexion.close()

        return redirect(url_for("login"))

    return render_template(
        "registro.html",
        carreras=CARRERAS
    )


# ============================================================
# CHAT
# ============================================================

@app.route("/chat")
def chat():

    # --------------------------------------------------------
    # Verificar sesión
    # --------------------------------------------------------

    if "matricula" not in session:

        return redirect(url_for("login"))

    # --------------------------------------------------------
    # Recuperar datos del alumno
    # --------------------------------------------------------

    nombre = session.get("nombre", "")
    carrera = session.get("carrera", "")
    matricula = session.get("matricula", "")

    # --------------------------------------------------------
    # Enviar datos a chat.html
    # --------------------------------------------------------

    return render_template(
        "chat.html",
        nombre=nombre,
        carrera=carrera,
        matricula=matricula
    )


# ============================================================
# CHATBOT
# ============================================================

@app.route("/chatbot", methods=["POST"])
def chatbot():

    # --------------------------------------------------------
    # Verificar sesión
    # --------------------------------------------------------

    if "matricula" not in session:

        return jsonify({
            "respuesta": "Tu sesión ha terminado. Inicia sesión nuevamente."
        }), 401

    # --------------------------------------------------------
    # Obtener información enviada desde JavaScript
    # --------------------------------------------------------

    datos = request.get_json(silent=True)

    if not datos:

        return jsonify({
            "respuesta": "No se recibió la pregunta."
        })

    mensaje = datos.get("mensaje", "").strip()

    tramite = datos.get("tramite")

    # --------------------------------------------------------
    # Validar mensaje
    # --------------------------------------------------------

    if not mensaje:

        return jsonify({
            "respuesta": "Escribe una pregunta para poder ayudarte."
        })

    # --------------------------------------------------------
    # Carrera del alumno
    # --------------------------------------------------------

    carrera = session.get(
        "carrera",
        ""
    )

    # --------------------------------------------------------
    # Buscar respuesta
    # --------------------------------------------------------

    respuesta = buscar_respuesta(
        mensaje,
        carrera,
        tramite
    )

    return jsonify({
        "respuesta": respuesta
    })


# ============================================================
# CERRAR SESIÓN
# ============================================================

@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("login"))


# ============================================================
# EJECUTAR APLICACIÓN
# ============================================================

if __name__ == "__main__":

    app.run(
        debug=True
    )