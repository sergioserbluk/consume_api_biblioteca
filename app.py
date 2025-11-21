from flask import request
from flask import Flask, jsonify
import json, os
from flask_cors import CORS # pip install flask-cors
app = Flask(__name__)
CORS(app) # Necesario en desarrollo si el frontend está en OTRO origen (puerto/dominio). 
           # Sin esto, el navegador bloquea la petición por CORS (Postman no se ve afectado).
from coneccion import conectar_bd, desconectar_bd
@app.route('/api/libros', methods=['GET'])
def obtener_libros():
    try:
        conexion = conectar_bd()
        if conexion is None:
            return jsonify({"error": "No se pudo conectar a la base de datos"}), 500
        
        cursor = conexion.cursor(dictionary=True)
        
        # Consulta mejorada que une las tablas para obtener información completa
        query = """
        SELECT 
            t.isbn,
            t.nombre as titulo,
            t.descripcion,
            t.resumen,
            t.anio_publicacion as año_publicacion,
            t.edicion,
            t.encuadernacion,
            t.cantidad,
            e.nombre as editorial,
            g.nombre as genero,
            GROUP_CONCAT(CONCAT(a.nombre, ' ', a.apellido) SEPARATOR ', ') as autor
        FROM titulos t
        LEFT JOIN editoriales e ON t.editorial_id = e.id_editorial
        LEFT JOIN generos g ON t.genero_id = g.id_genero
        LEFT JOIN titulosyautores ta ON t.isbn = ta.isbn
        LEFT JOIN autores a ON ta.autor_id = a.id_autor
        GROUP BY t.isbn
        ORDER BY t.nombre
        """
        
        cursor.execute(query)
        libros = cursor.fetchall()
        cursor.close()
        desconectar_bd(conexion)
        
        return jsonify(libros)
        
    except Exception as e:
        print(f"Error en obtener_libros: {str(e)}")
        return jsonify({"error": f"Error interno del servidor: {str(e)}"}), 500

@app.route('/api/test', methods=['GET'])
def test_conexion():
    """Ruta de prueba para verificar la conexión a la base de datos"""
    try:
        from coneccion import conectar_bd, desconectar_bd
        conexion = conectar_bd()
        if conexion is None:
            return jsonify({"status": "error", "message": "No se pudo conectar a la base de datos"}), 500
        
        cursor = conexion.cursor()
        cursor.execute("SELECT 1")
        result = cursor.fetchone()
        cursor.close()
        desconectar_bd(conexion)
        
        return jsonify({"status": "success", "message": "Conexión exitosa a la base de datos"})
        
    except Exception as e:
        return jsonify({"status": "error", "message": f"Error: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(debug=True)

