import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

class AppNeveras:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestión de Reparación de Neveras")
        self.root.geometry("700x550")

        # --- 1. SECCIÓN DE ENTRADA DE DATOS ---
        frame_entrada = tk.LabelFrame(root, text=" Registrar Nueva Nevera ", padx=10, pady=10)
        frame_entrada.pack(pady=10, fill="x", padx=15)

        tk.Label(frame_entrada, text="Nombre del Solicitante:").grid(row=0, column=0, sticky="w", pady=2)
        self.entry_solicitante = tk.Entry(frame_entrada, width=30)
        self.entry_solicitante.grid(row=0, column=1, pady=2, padx=5)

        tk.Label(frame_entrada, text="Problema (Asunto):").grid(row=1, column=0, sticky="w", pady=2)
        self.entry_asunto = tk.Entry(frame_entrada, width=30)
        self.entry_asunto.grid(row=1, column=1, pady=2, padx=5)

        tk.Label(frame_entrada, text="Descripción:").grid(row=2, column=0, sticky="w", pady=2)
        self.entry_descripcion = tk.Entry(frame_entrada, width=30)
        self.entry_descripcion.grid(row=2, column=1, pady=2, padx=5)

        btn_registrar = tk.Button(frame_entrada, text="Registrar Nevera", command=self.crear_ticket, bg="#bbf7d0")
        btn_registrar.grid(row=3, column=0, columnspan=2, pady=10)

        # --- 2. SECCIÓN DE VISUALIZACIÓN (LA TABLA) ---
        columnas = ("ID", "Solicitante", "Asunto", "Estado", "Fecha Inicio", "Fecha Cierre")
        self.tabla = ttk.Treeview(root, columns=columnas, show="headings")
        
        for col in columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, width=100, anchor="center")
        
        self.tabla.pack(pady=10, fill="both", expand=True, padx=15)

        # --- 3. SECCIÓN DE ACCIONES (BOTONES DE ESTADO) ---
        frame_acciones = tk.Frame(root)
        frame_acciones.pack(pady=10)

        btn_proceso = tk.Button(frame_acciones, text=" Poner en Proceso", command=lambda: self.cambiar_estado("en proceso"), bg="#fef08a")
        btn_proceso.pack(side="left", padx=10)

        btn_cerrar = tk.Button(frame_acciones, text="✅ Cerrar Ticket", command=lambda: self.cambiar_estado("cerrado"), bg="#fca5a5")
        btn_cerrar.pack(side="left", padx=10)

        # Cargar datos iniciales
        self.actualizar_tabla()

    # --- 4. MÉTODOS DE LA APLICACIÓN ---
    def crear_ticket(self):
        solicitante = self.entry_solicitante.get()
        asunto = self.entry_asunto.get()
        descripcion = self.entry_descripcion.get()

        if not solicitante or not asunto:
            messagebox.showwarning("Advertencia", "Por favor llena el Solicitante y el Asunto.")
            return

        fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")   
        estado_inicial = "abierto"
        fecha_cierre = "pendiente"  

        conexion = sqlite3.connect("tickets.db")
        intermediario = conexion.cursor()
        instruccion_sql = """
        INSERT INTO Ticket (solicitante, asunto, descripcion, fecha_inicio, fecha_cierre, estado)
        VALUES (?, ?, ?, ?, ?, ?)
        """
        valores = (solicitante, asunto, descripcion, fecha_actual, fecha_cierre, estado_inicial)
        intermediario.execute(instruccion_sql, valores)
        conexion.commit()
        conexion.close()

        self.entry_solicitante.delete(0, tk.END)
        self.entry_asunto.delete(0, tk.END)
        self.entry_descripcion.delete(0, tk.END)

        self.actualizar_tabla()

    def cambiar_estado(self, nuevo_estado):
        # 1. Detectar qué fila está seleccionada
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Atención", "Por favor, selecciona una nevera de la tabla primero.")
            return

        # 2. Obtener los valores de la fila seleccionada (el ID es el primer elemento)
        valores_fila = self.tabla.item(seleccion)['values']
        ticket_id = valores_fila[0]

        conexion = sqlite3.connect("tickets.db")
        intermediario = conexion.cursor()

        # 3. Si se cierra el ticket, guardamos la fecha de fin; si no, queda pendiente
        if nuevo_estado == "cerrado":
            fecha_fin = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            instruccion_sql = "UPDATE Ticket SET estado = ?, fecha_cierre = ? WHERE id = ?"
            valores = (nuevo_estado, fecha_fin, ticket_id)
        else:
            instruccion_sql = "UPDATE Ticket SET estado = ? WHERE id = ?"
            valores = (nuevo_estado, ticket_id)

        intermediario.execute(instruccion_sql, valores)
        conexion.commit()
        conexion.close()

        messagebox.showinfo("Actualizado", f"El ticket ID {ticket_id} ahora está: {nuevo_estado}")
        self.actualizar_tabla()

    def actualizar_tabla(self):
        # Limpiar filas viejas
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)

        conexion = sqlite3.connect("tickets.db")
        intermediario = conexion.cursor()
        
        # Seleccionar todos los tickets
        instruccion_sql = "SELECT id, solicitante, asunto, estado, fecha_inicio, fecha_cierre FROM Ticket"
        intermediario.execute(instruccion_sql)
        tickets = intermediario.fetchall()
        conexion.close()

        for ticket in tickets:
            self.tabla.insert("", tk.END, values=ticket)

if __name__ == "__main__":
    ventana_principal = tk.Tk()
    app = AppNeveras(ventana_principal)
    ventana_principal.mainloop()