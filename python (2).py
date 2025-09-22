from flask_login import UserMixin
from conexion.conexion import crear_conexion

class Usuario(UserMixin):
    def __init__(self, id_usuario, nombre, email, password):
        self.id = id_usuario
        self.nombre = nombre
        self.email = email
        self.password = password

    @staticmethod
    def obtener_por_id(id_usuario):
        conexion = crear_conexion()
        if conexion:
            try:
                cursor = conexion.cursor(dictionary=True)
                cursor.execute("SELECT * FROM usuarios WHERE id_usuario = %s", (id_usuario,))
                usuario = cursor.fetchone()
                if usuario:
                    return Usuario(id_usuario=usuario['id_usuario'], 
                                  nombre=usuario['nombre'], 
                                  email=usuario['email'], 
                                  password=usuario['password'])
            except Error as e:
                print(f"Error al obtener usuario por ID: {e}")
            finally:
                if conexion.is_connected():
                    cursor.close()
                    conexion.close()
        return None

    @staticmethod
    def obtener_por_email(email):
        conexion = crear_conexion()
        if conexion:
            try:
                cursor = conexion.cursor(dictionary=True)
                cursor.execute("SELECT * FROM usuarios WHERE email = %s", (email,))
                usuario = cursor.fetchone()
                if usuario:
                    return Usuario(id_usuario=usuario['id_usuario'], 
                                  nombre=usuario['nombre'], 
                                  email=usuario['email'], 
                                  password=usuario['password'])
            except Error as e:
                print(f"Error al obtener usuario por email: {e}")
            finally:
                if conexion.is_connected():
                    cursor.close()
                    conexion.close()
        return None

    @staticmethod
    def crear_usuario(nombre, email, password):
        conexion = crear_conexion()
        if conexion:
            try:
                cursor = conexion.cursor()
                cursor.execute("INSERT INTO usuarios (nombre, email, password) VALUES (%s, %s, %s)", 
                              (nombre, email, password))
                conexion.commit()
                return cursor.lastrowid
            except Error as e:
                print(f"Error al crear usuario: {e}")
                return None
            finally:
                if conexion.is_connected():
                    cursor.close()
                    conexion.close()
        return None