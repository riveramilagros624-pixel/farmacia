"""Modelos de datos de referencia para el sistema Farmacia Ventas."""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Medicamento:
    nombre: str
    principio_activo: str
    registro_sanitario: str
    procedencia: str = ""
    precio_venta: float = 0.0
    stock: int = 0
    estado: bool = True
    sector: str = "Ventas"


@dataclass
class Cliente:
    nombres: str
    dni: str
    telefono: str = ""
    correo: str = ""
    direccion: str = ""


@dataclass
class Venta:
    id_cliente: int
    metodo_pago: str
    total: float


@dataclass
class DetalleVenta:
    id_venta: int
    id_medicamento: int
    cantidad: int
    precio_unitario: float
    subtotal: float


@dataclass
class ComprobanteVenta:
    id_venta: int
    tipo_comprobante: str
    ruc: Optional[str] = None
    razon_social: Optional[str] = None
    direccion_fiscal: Optional[str] = None
