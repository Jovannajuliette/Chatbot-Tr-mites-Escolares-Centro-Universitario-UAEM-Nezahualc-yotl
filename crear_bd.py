import sqlite3


# ============================================================
# CONFIGURACIÓN
# ============================================================

NOMBRE_BD = "chatbot.db"


# ============================================================
# FUNCIÓN PARA CREAR LA BASE DE DATOS
# ============================================================

def crear_base_datos():

    # Conectar con SQLite
    conexion = sqlite3.connect(NOMBRE_BD)

    # Crear cursor
    cursor = conexion.cursor()


    # ========================================================
    # TABLA DE ALUMNOS
    # ========================================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alumnos (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            nombre TEXT NOT NULL,

            matricula TEXT NOT NULL UNIQUE,

            carrera TEXT NOT NULL,

            password TEXT NOT NULL

        )
    """)


    # ========================================================
    # TABLA DE TRÁMITES
    # ========================================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tramites (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            categoria TEXT NOT NULL,

            carrera TEXT NOT NULL,

            pregunta TEXT NOT NULL,

            respuesta TEXT NOT NULL,

            palabras_clave TEXT

        )
    """)


    # ========================================================
    # GUARDAR CAMBIOS
    # ========================================================

    conexion.commit()


    # ========================================================
    # CERRAR CONEXIÓN
    # ========================================================

    conexion.close()


    print("==============================================")
    print(" BASE DE DATOS CREADA CORRECTAMENTE")
    print("==============================================")
    print(f"Archivo creado: {NOMBRE_BD}")
    print("")
    print("Tablas creadas:")
    print("1. alumnos")
    print("2. tramites")
    print("==============================================")


# ============================================================
# EJECUTAR FUNCIÓN
# ============================================================

if __name__ == "__main__":

    crear_base_datos()