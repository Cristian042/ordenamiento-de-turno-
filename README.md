- Gestor de Reparación de Neveras (Ticket Management System)
- Descripción General
Aplicación de escritorio diseñada para administrar, controlar y hacer seguimiento al ciclo de vida de los servicios de soporte técnico y reparación de neveras. El sistema funciona como el director técnico del taller: organiza las solicitudes entrantes, mantiene un registro histórico inmutable y permite actualizar el estado de cada servicio en tiempo real.

- Características Principales (CRUD Completo)
Registro de Tickets (Create): Captura de datos del cliente, el asunto y la descripción detallada del problema, registrando automáticamente la fecha y hora exacta de inicio del servicio.

Visualización en Tiempo Real (Read): Interfaz gráfica que muestra el listado completo de servicios activos y cerrados mediante un componente de tabla (Treeview).

Gestión de Estados (Update): Capacidad para seleccionar un ticket específico y transicionar su estado ("abierto", "en proceso", "cerrado"), registrando la estampa de tiempo (timestamp) de finalización.

Eliminación de Registros (Delete): Borrado seguro de registros en la base de datos con validación previa (sistema de confirmación tipo "VAR" para evitar eliminaciones accidentales).

- Arquitectura y Tecnologías
Este proyecto fue construido aplicando los fundamentos de la Programación Orientada a Objetos (POO). Toda la aplicación está encapsulada en una clase principal (AppNeveras), donde la ventana funciona como el objeto base y los elementos de la interfaz son sus atributos, manteniendo el código limpio y modular.

Lenguaje: Python 3

Interfaz Gráfica (GUI): Tkinter (Librería estándar de Python)

Base de Datos: SQLite3 (Base de datos relacional integrada y sin servidor)

Lógica de Datos: Consultas parametrizadas en SQL puro para prevenir inyecciones SQL y garantizar la integridad de la información.
