# exportar_mangas.py
import os
import psycopg2
import psycopg2.extras
import openpyxl
from dotenv import load_dotenv

# 1. Cargar las credenciales desde el archivo .env
load_dotenv()
URL_SUPABASE = os.getenv("DATABASE_URL")

def ejecutar_todo():
    print("Conectando a la base de datos en Supabase...")
    
    try:
        # 2. Establecer la conexión
        conn = psycopg2.connect(URL_SUPABASE)
        cursor = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
        
        # 3. Preparar la estructura en la nube (Seguro para ejecutar varias veces)
        print("Verificando la tabla 'catalogo_mangas'...")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS catalogo_mangas (
                id SERIAL PRIMARY KEY,
                titulo VARCHAR(100),
                precio DECIMAL(6,2)
            );
        """)
        
        # Insertar un dato de prueba (cada vez que corran el script, se agregará uno nuevo)
        cursor.execute("INSERT INTO catalogo_mangas (titulo, precio) VALUES ('Monster Tomo 1', 249.00);")
        conn.commit()
        print("Nuevo manga registrado en la nube.")
        
        # 4. EXTRAER LOS DATOS (Tu logro de la semana)
        print("Extrayendo inventario...")
        cursor.execute("SELECT titulo, precio FROM catalogo_mangas;")
        mangas_reales = cursor.fetchall()
        
        # 5. Generar el reporte en Excel
        wb = openpyxl.Workbook()
        hoja = wb.active
        hoja.title = "Inventario"
        
        # Escribir los encabezados
        hoja.append(["Título", "Precio"])
        
        # Escribir los datos extraídos
        for manga in mangas_reales:
            hoja.append([manga["titulo"], manga["precio"]])
            
        # Guardar el archivo
        nombre_archivo = "reporte_mangas.xlsx"
        wb.save(nombre_archivo)
        print(f"¡Éxito total! Archivo '{nombre_archivo}' generado en tu carpeta actual.")
        
    except Exception as e:
        print(f"Ocurrió un error: {e}")
        
    finally:
        # 6. Cerrar las conexiones limpiamente
        if 'cursor' in locals():
            cursor.close()
        if 'conn' in locals():
            conn.close()

if __name__ == "__main__":
    ejecutar_todo()
