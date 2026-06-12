from flask import Flask, jsonify
import psycopg2
import os

app = Flask(__name__)

# Lectura de Variables de Entorno
APP_NAME = os.getenv("APP_NAME", "Aplicación Flask por Defecto")
VERSION = os.getenv("APP_VERSION", "2.0.0")
DB_HOST = os.getenv("DB_HOST", "db")
DB_NAME = os.getenv("DB_NAME", "empresa")
DB_USER = os.getenv("DB_USER", "admin")
DB_PASSWORD = os.getenv("DB_PASSWORD", "admin123")

def obtener_conexion():
    return psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )

@app.route("/")
def inicio():
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("SELECT version();")
        version_db = cursor.fetchone()[0]
        
        cursor.close()
        conexion.close()

        return f"""
        <h1>{APP_NAME}</h1>
        <h2>Versión: {VERSION}</h2>
        <p><b>Estado:</b> Conexión exitosa a PostgreSQL</p>
        <p><small>{version_db}</small></p>
        """
    except Exception as e:
        return f"<h1>Error de conexión</h1><p>{str(e)}</p>"

@app.route("/productos")
def listar_productos():
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("SELECT id, nombre, precio, stock FROM productos;")
        productos_db = cursor.fetchall()
        
        cursor.close()
        conexion.close()
        
        lista_productos = []
        for p in productos_db:
            lista_productos.append({
                "id": p[0],
                "nombre": p[1],
                "precio": float(p[2]),
                "stock": p[3]
            })
            
        return jsonify(lista_productos)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)