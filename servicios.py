"""
Capa de acceso a los servicios de Farmacia Ventas.
Se conservan las consultas y la conexión que ya utiliza la aplicación.
"""
from conexion import (
    supabase,
    obtener_medicamentos,
    obtener_clientes,
    obtener_ventas,
    obtener_detalle_ventas,
    obtener_comprobantes,
)

__all__ = [
    "supabase",
    "obtener_medicamentos",
    "obtener_clientes",
    "obtener_ventas",
    "obtener_detalle_ventas",
    "obtener_comprobantes",
]
