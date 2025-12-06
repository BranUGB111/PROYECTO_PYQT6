import sqlite3

#creación d la base de datos
class Conexion():
    def __init__(self):
        try:
            self.con = sqlite3.connect("Aurrea.db")
            self.crearTablas()
        except Exception as ex:
            print(ex)

    def crearTablas(self):
        sql_create_tablel = """ CREATE TABLE IF NOT EXISTS usuarios
        (id INTEGER PRIMARY KEY AUTOINCREMENT, 
        nombre TEXT,
        usuario TEXT UNIQUE, 
        clave TEXT) """
        cur = self.con.cursor()
        cur.execute(sql_create_tablel)
        cur.close()
        self.crearAdmin()

    def conectar(self):
        return self.con
#Diseño del login
