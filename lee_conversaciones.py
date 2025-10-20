import sqlite3
import os
import json

# Define la ruta al archivo de la base de datos
DB_PATH = "conversations.db"

def inspeccionar_db():
    """
    Se conecta a la base de datos 'conversations.db', lee el contenido de
    todas las tablas y lo imprime de forma estructurada en la consola.
    """
    if not os.path.exists(DB_PATH):
        print(f"❌ Error: No se encontró la base de datos en la ruta '{DB_PATH}'.")
        print("Asegúrate de ejecutar 'main.py' para generar el archivo.")
        return

    print(f"🕵️  Inspeccionando la base de datos completa en '{DB_PATH}'...")
    
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        # Obtener la lista de todas las tablas en la base de datos
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name;")
        tablas = [row['name'] for row in cursor.fetchall()]
        
        if not tablas:
            print("La base de datos está vacía, no se encontraron tablas.")
            return

        # Iterar sobre cada tabla y mostrar su contenido
        for nombre_tabla in tablas:
            print("\n" + "=" * 80)
            print(f"  TABLA: {nombre_tabla.upper()}")
            print("=" * 80)

            cursor.execute(f"SELECT * FROM {nombre_tabla};")
            registros = cursor.fetchall()

            if not registros:
                print(">> Esta tabla no contiene registros.")
                continue
            
            # Imprimir cada registro de la tabla
            for i, registro in enumerate(registros):
                print(f"\n--- Fila #{i + 1} ---")
                
                # Iterar sobre cada columna del registro
                for columna in registro.keys():
                    valor = registro[columna]
                    
                    # Tratamiento especial para la columna 'message_data'
                    if columna == 'message_data' and valor:
                        try:
                            # Intenta formatear como JSON para mejor legibilidad
                            datos_json = json.loads(valor)
                            valor_formateado = json.dumps(datos_json, indent=4, ensure_ascii=False)
                            print(f"  🔹 {columna}: (JSON)\n{valor_formateado}")
                        except (json.JSONDecodeError, TypeError):
                            # Si no es JSON, lo muestra como texto
                            print(f"  🔹 {columna}: {valor}")
                    else:
                        print(f"  🔹 {columna}: {valor}")
                
    except Exception as e:
        print(f"\n❌ Ocurrió un error inesperado durante la inspección: {e}")
    finally:
        if 'conn' in locals() and conn:
            conn.close()
            print("\n" + "=" * 80)
            print("✅ Inspección completada. Conexión a la base de datos cerrada.")

if __name__ == "__main__":
    inspeccionar_db()