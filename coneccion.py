import mysql.connector
def conectar_bd():
    try:
        conexion = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="biblioteca"
        )
        print("Conexión exitosa a la base de datos")
        return conexion
    except mysql.connector.Error as err:
        print(f"Error al conectar a la base de datos: {err}")
        return None
def desconectar_bd(conexion):
    if conexion:
        conexion.close()
        print("Conexión cerrada")
        return None
    return conexion
if __name__ == "__main__":
    conn = conectar_bd()
    # Aquí puedes agregar código para interactuar con la base de datos
    conn = desconectar_bd(conn)
    
    