# FARMACIA VENTAS

Sistema de gestión y ventas de medicamentos desarrollado con Python, Streamlit y Supabase.

## Funcionalidades actuales

- Panel principal con indicadores de medicamentos, clientes y ventas.
- Registro y consulta de medicamentos.
- Registro y consulta de clientes.
- Registro de ventas.
- Selección de método de pago: efectivo, Yape, Plin o tarjeta.
- Generación y registro de comprobantes: boleta simple, boleta electrónica y factura.
- Descuento de stock después de registrar una venta.
- Historial de ventas con fecha y hora de Perú.

## Estructura

- `app.py`: interfaz principal de Farmacia Ventas.
- `conexion.py`: conexión a Supabase y consultas.
- `servicios.py`: capa que reúne los servicios utilizados por la aplicación.
- `modelos.py`: modelos de referencia para medicamentos, clientes, ventas y comprobantes.
- `.streamlit/config.toml`: apariencia de Streamlit.
- `.streamlit/secrets.toml.example`: ejemplo de configuración de secretos.
- `database/schema.sql`: esquema SQL de referencia.
- `docs/PRESENTACION.md`: descripción del proyecto.
- `tests/README.md`: pruebas manuales sugeridas.
- `requirements.txt`: dependencias.

## Ejecutar localmente

1. Instala Python.
2. Abre esta carpeta en Visual Studio Code.
3. Instala las dependencias:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Crea un archivo `.env` en la raíz con tus credenciales:

   ```env
   SUPABASE_URL=https://TU-PROYECTO.supabase.co
   SUPABASE_KEY=TU_CLAVE_PUBLISHABLE
   ```

5. Ejecuta:

   ```bash
   python -m streamlit run app.py
   ```

## Publicar en Streamlit Community Cloud

1. Sube esta carpeta a un repositorio de GitHub.
2. En https://share.streamlit.io/ selecciona **New app**.
3. Elige el repositorio, la rama y `app.py` como archivo principal.
4. En **Settings > Secrets**, configura:

   ```toml
   SUPABASE_URL = "https://TU-PROYECTO.supabase.co"
   SUPABASE_KEY = "TU_CLAVE_PUBLISHABLE"
   ```

5. Guarda y despliega.

## Seguridad y base de datos

- No subas `.env` ni `.streamlit/secrets.toml` a GitHub.
- Usa la clave publishable/anon; nunca coloques una clave `service_role` en la aplicación.
- Revisa las políticas RLS de Supabase para permitir únicamente las operaciones necesarias.
- `database/schema.sql` es una referencia para una instalación nueva. Si ya tienes tablas y registros, no lo ejecutes sin comparar primero el esquema actual.
- El registro de una venta en el código actual realiza varias operaciones consecutivas (venta, detalle, comprobante y actualización de stock). Para consistencia transaccional en producción, se recomienda mover ese proceso a una función RPC de PostgreSQL.
