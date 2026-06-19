import sqlite3

def ver_tickets_abiertos():

    conexion = sqlite3.connect("tickets.db")
    intermediario = conexion.cursor()

    instruccion_sql = "SELECT id, solicitante, asunto, estado FROM Ticket WHERE solicitante = 'Maria'"
      
    intermediario.execute(instruccion_sql)
    
    tickets = intermediario.fetchall()
    
    conexion.close()

    print("---Ticktes pendientes---")
    for ticket in tickets:
        print(f"[{ticket[0]}] {ticket[1]} reporta: {ticket[2]} | Estado: {ticket[3]}")

ver_tickets_abiertos()