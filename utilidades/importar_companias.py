import csv
import sqlite3

DB_PATH = "./data/almacen.db"
CSV_PATH = "./Recursos/Bd/Companias.csv"

conn = sqlite3.connect(DB_PATH)

try:
    with open(CSV_PATH, mode="r", encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f)
        # Si tu CSV tiene cabecera 'nombre', puedes omitirla o usar csv.DictReader
        nombres_limpios = (
            fila[0].strip() for fila in reader if fila and fila[0].strip()
        )
        # Evita IntegrityError por duplicados dentro del CSV manteniendo orden
        filas = [(nombre,) for nombre in dict.fromkeys(nombres_limpios)]

    with conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM companias;")
        cursor.executemany(
            "INSERT INTO companias (nombre) VALUES (?);",
            filas,
        )

    print(f"Importación completada: {len(filas)} compañías únicas insertadas.")

except sqlite3.IntegrityError as e:
    print(f"Error de integridad (posible duplicado o restricción): {e}")
except Exception as e:
    print(f"Error: {e}")
finally:
    conn.close()
