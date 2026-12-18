import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from supabase import create_client

# En ejecución local lee .env. En Streamlit Cloud utiliza Settings > Secrets.
load_dotenv(Path(__file__).with_name(".env"))

try:
    SUPABASE_URL = st.secrets.get("SUPABASE_URL")
    SUPABASE_KEY = st.secrets.get("SUPABASE_KEY")
except Exception:
    SUPABASE_URL = None
    SUPABASE_KEY = None

SUPABASE_URL = SUPABASE_URL or os.getenv("SUPABASE_URL")
SUPABASE_KEY = SUPABASE_KEY or os.getenv("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    raise ValueError(
        "Faltan SUPABASE_URL y SUPABASE_KEY. "
        "Configúralos en el archivo .env (local) o en Streamlit Cloud > Settings > Secrets."
    )

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)


def obtener_medicamentos():
    return supabase.table("medicamentos").select("*").execute().data or []


def obtener_clientes():
    return supabase.table("clientes").select("*").execute().data or []


def obtener_ventas():
    return supabase.table("ventas").select("*").execute().data or []


def obtener_detalle_ventas():
    return supabase.table("detalle_ventas").select("*").execute().data or []


def obtener_comprobantes():
    # El app.py registra los comprobantes en esta tabla.
    return supabase.table("comprobantes_ventas").select("*").execute().data or []
