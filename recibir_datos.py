import sqlite3
from datetime import datetime
def crear_ticket(solicitante, asunto, descripcion):
    conexion = sqlite3.connect("tickets.db")
    intermediario = conexion.cursor()

#fechas

    fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")   
    estado_inicial = "abierto"
    fecha_cierre = "pendiente"  

    instruccion_sql = """
    INSERT INTO Ticket (solicitante, asunto, descripcion,  fecha_inicio, fecha_cierre, estado)
    VALUES (?, ?, ?, ?, ?, ?)
    """

    valores = (solicitante, asunto, descripcion,  fecha_actual, fecha_cierre, estado_inicial)

    intermediario.execute(instruccion_sql, valores)
    conexion.commit()
    conexion.close()

    print(f"ticket de '{asunto}' creado para {solicitante}")

