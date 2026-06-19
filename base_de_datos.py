import sqlite3
conexion = sqlite3.connect("tickets.db") 
intermediario = conexion.cursor()
instruccion_sql = """
CREATE TABLE IF NOT EXISTS Ticket (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    solicitante TEXT NOT NULL,
    asunto TEXT NOT NULL,
    descripcion TEXT, 
    fecha_inicio TEXT NOT NULL,
    fecha_cierre TEXT,
    estado TEXT NOT NULL) 
"""
intermediario.execute(instruccion_sql)
conexion.commit()
conexion.close()

print("base de datos creada")