import streamlit as st
import pandas as pd
from fpdf import FPDF
import base64
from datetime import datetime

# CONFIGURACIÓN DE PÁGINA
st.set_page_config(page_title="Expert Cocinas Pro", layout="wide", initial_sidebar_state="collapsed")

# ESTILOS CSS
st.markdown("""
    <style>
    [data-testid="stSidebarNav"] {display: none;}
    .stButton>button { width: 100%; border-radius: 8px; height: 3.5em; background-color: #1e293b; color: white; font-weight: bold; }
    .main-header { background-color: #f8f9fa; padding: 20px; border-radius: 10px; border-left: 5px solid #2c3e50; margin-bottom: 20px; }
    </style>
    """, unsafe_allow_html=True)

if 'page' not in st.session_state:
    st.session_state.page = "presupuesto"

# NAVEGACIÓN SUPERIOR
st.title("🪚 Expert Cocinas: Sistema de Gestión")
nav = st.columns(4)
if nav[0].button("📄 Presupuesto Venta"): st.session_state.page = "presupuesto"
if nav[1].button("🏭 Ficha Taller"): st.session_state.page = "fabrica"
if nav[2].button("🛒 Lista Compras"): st.session_state.page = "compras"
if nav[3].button("💰 Gastos / Nómina"): st.session_state.page = "gastos"

# FUNCIÓN PDF
def generar_pdf(datos, items):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_fill_color(30, 41, 59)
    pdf.rect(0, 0, 210, 35, 'F')
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Arial", 'B', 18)
    pdf.cell(190, 15, "PRESUPUESTO TECNICO COMERCIAL", ln=True, align='C')
    pdf.set_text_color(0, 0, 0)
    pdf.ln(25)
    pdf.set_font("Arial", 'B', 10)
    pdf.cell(100, 6, f"CLIENTE: {datos['cliente'].upper()}", ln=True)
    pdf.ln(10)
    pdf.set_font("Arial", 'B', 10)
    pdf.set_fill_color(240, 240, 240)
    pdf.cell(110, 10, "CONCEPTO", 1, 0, 'C', True)
    pdf.cell(40, 10, "CANT", 1, 0, 'C', True)
    pdf.cell(40, 10, "TOTAL", 1, 1, 'C', True)
    pdf.set_font("Arial", size=9)
    for i in items:
        if i['cant'] > 0:
            pdf.cell(110, 10, i['nom'], 1)
            pdf.cell(40, 10, str(i['cant']), 1, 0, 'C')
            pdf.cell(40, 10, f"${(i['cant']*i['pre']):,.2f}", 1, 1, 'R')
    pdf.ln(10)
    pdf.set_font("Arial", 'B', 10)
    pdf.cell(0, 5, "TERMINOS Y CONDICIONES:", ln=True)
    pdf.set_font("Arial", size=7)
    terminos = [
        "1. El metro lineal puede variar; ajuste en factura segun cantidad real.",
        "2. Cantidad minima de fabricacion: 3mts.",
        "3. Ordenes > 6mt2 tienen descuento sobre costos unitarios.",
        "4. Precios sujetos a variacion de costos de produccion.",
        "8. Pago: 70% anticipo para fabricar y 30% al instalar.",
        "10. Entrega: 20 dias habiles tras pago."
    ]
    for t in terminos: pdf.cell(0, 4, t, ln=True)
    return pdf.output(dest='S').encode('latin-1')

# VISTAS
if st.session_state.page == "presupuesto":
    st.header("📄 Generador de Cotización")
    cli = st.text_input("Nombre Cliente")
    items_list = ["Módulos Bajos (m)", "Módulos Altos (m)", "Cuarzo Estelar (m)", "Torre Hornos (un)"]
    lista_v = []; total_v = 0
    for idx, n in enumerate(items_list):
        ca, cb, cc = st.columns([2,1,1])
        cant = cb.number_input(f"Cant {n}", min_value=0.0, key=f"v_{idx}")
        prec = cc.number_input(f"Precio $ {n}", min_value=0.0, key=f"p_{idx}")
        total_v += (cant * prec); lista_v.append({"nom": n, "cant": cant, "pre": prec})
    
    if st.button("📥 DESCARGAR PDF"):
        if cli:
            pdf_bytes = generar_pdf({"cliente":cli, "total":total_v}, lista_v)
            b64 = base64.b64encode(pdf_bytes).decode()
            st.markdown(f'<a href="data:application/octet-stream;base64,{b64}" download="Venta_{cli}.pdf">Click para descargar</a>', unsafe_allow_html=True)

elif st.session_state.page == "fabrica":
    st.header("🏭 Especificaciones de Taller (11 Módulos)")
    modulos = [
        {"DESC": "MOD 1: Nevera + Aereo", "W": 92, "P": 80, "A": 230},
        {"DESC": "MOD 2: Horno/Micro + Gavetas", "W": 60, "P": 60, "A": 230},
        {"DESC": "MOD 3: Despensa + Platera", "W": 50, "P": 60, "A": 230},
        {"DESC": "MOD 4: Mueble Base", "W": 35, "P": 60, "A": 75},
        {"DESC": "MOD 5: Fregadero", "W": 160, "P": 60, "A": 75},
        {"DESC": "MOD 6: Tope Cocina", "W": 100, "P": 60, "A": 75},
        {"DESC": "MOD 7: Campana Integral", "W": 114, "P": 35, "A": 80},
        {"DESC": "MOD 8: Isla 3 Gavetas", "W": 116, "P": 60, "A": 87},
        {"DESC": "MOD 9: Condimentero Isla", "W": 24, "P": 60, "A": 87},
        {"DESC": "MOD 10: Vinera Isla", "W": 62, "P": 60, "A": 87},
        {"DESC": "Repisas Aereas", "W": 65, "P": 35, "A": 6}
    ]
    st.table(pd.DataFrame(modulos))

elif st.session_state.page == "compras":
    st.header("🛒 Lista de Materiales")
    st.checkbox("Tornillos 6x2"); st.checkbox("Patas PVC 10/15cm"); st.checkbox("Bisagras Cierre Lento")