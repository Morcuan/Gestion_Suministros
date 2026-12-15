#!/usr/bin/env python3
# --------------------------------------------------#
# Modulo: main.py                                   #
# Descripción: Punto de entrada de la aplicación    #
# Autor: Antonio Morales                            #
# Fecha: 2026-02-09                                 #
# Estado: DEFINITIVO                                #
# --------------------------------------------------#

import os
import sqlite3
import sys

from PySide6.QtWidgets import QApplication

from main_window import MainWindow

BASE_DIR = os.path.dirname(os.path.abspath(__file__))  #
APP_NAME = "gestion-suministros"  #

# Detección automática de entorno (Producción vs Desarrollo)
ES_PRODUCCION = BASE_DIR.startswith("/usr/share") or BASE_DIR.startswith("/opt")  #

if ES_PRODUCCION:  # [cite: 4]
    # Entorno de Producción (Instalado mediante paquete .deb)[cite: 4]
    DATA_DIR = os.path.join(
        os.path.expanduser("~"), ".local", "share", APP_NAME
    )  # [cite: 4]
else:  # [cite: 4]
    # Entorno de Desarrollo (Carpeta local Proyectos/gestion_suministros/data/)[cite: 4]
    DATA_DIR = os.path.join(BASE_DIR, "data")  # [cite: 4]

DB_PATH = os.path.join(DATA_DIR, "almacen.db")  # [cite: 4]

# Rutas a los scripts SQL dentro del paquete/proyecto
SQL_DIR = os.path.join(BASE_DIR, "data")
SCHEMA_SQL = os.path.join(SQL_DIR, "esquema.sql")
DATA_SQL = os.path.join(SQL_DIR, "datos.sql")


def ejecutar_scripts_iniciales(db_path):
    """Crea las tablas e inserta los datos maestros desde los archivos .sql."""
    conn = sqlite3.connect(db_path)
    try:
        for script_path in (SCHEMA_SQL, DATA_SQL):
            if not os.path.exists(script_path):
                raise FileNotFoundError(
                    f"No se encontró el script SQL requerido: {script_path}"
                )
            with open(script_path, "r", encoding="utf-8") as f:
                conn.executescript(f.read())
        conn.commit()
    except Exception:
        conn.close()
        # Si falla la inicialización, eliminamos la BD a medias para no dejarla corrupta
        if os.path.exists(db_path):
            os.remove(db_path)
        raise
    finally:
        conn.close()


def preparar_base_datos():
    """Asegura que el directorio de datos existe y que la BD está creada

    e inicializada sin machacar datos previos.
    """
    os.makedirs(DATA_DIR, exist_ok=True)  # [cite: 4]
    entorno = "PRODUCCIÓN" if ES_PRODUCCION else "MODO DESARROLLO"

    if not os.path.exists(DB_PATH):
        print(f"[{entorno}] Creando base de datos desde scripts SQL en: {DB_PATH}")
        ejecutar_scripts_iniciales(DB_PATH)
        print(f"[{entorno}] Base de datos inicializada correctamente.")
    else:
        print(f"[{entorno}] Usando base de datos existente: {DB_PATH}")


def main():
    # Asegurar la persistencia y disponibilidad de la BD antes de abrirla[cite: 4]
    preparar_base_datos()  # [cite: 4]

    # Crear aplicación Qt[cite: 4]
    app = QApplication(sys.argv)  # [cite: 4]
    app.setStyle("Fusion")  # [cite: 4]

    # Crear conexión a la base de datos (persistente durante toda la ejecución)[cite: 4]
    conn = sqlite3.connect(DB_PATH)  # [cite: 4]

    # Activar claves foráneas[cite: 4]
    conn.execute("PRAGMA foreign_keys = ON;")  # [cite: 4]

    # Permitir acceso a columnas por nombre[cite: 4]
    conn.row_factory = sqlite3.Row  # [cite: 4]

    # Pasar solo la conexión a la ventana principal[cite: 4]
    ventana = MainWindow(conn)  # [cite: 4]
    ventana.show()  # [cite: 4]

    # Ejecutar la aplicación[cite: 4]
    resultado = app.exec()  # [cite: 4]

    # Cerrar la conexión al salir[cite: 4]
    conn.close()  # [cite: 4]

    sys.exit(resultado)  # [cite: 4]


if __name__ == "__main__":  # [cite: 4]
    main()  # [cite: 4]
