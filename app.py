import streamlit as st
import json
import os

# Nombre del archivo donde guardaremos las deudas de forma permanente
DATABASE_FILE = "deudas.json"

# Nombres de tus amigos (puedes cambiar esta lista como quieras)
AMIGOS_INICIALES = ["Carlos", "Ana", "Miguel", "Tú"]

# Función para cargar los datos guardados
def cargar_datos():
    if os.path.exists(DATABASE_FILE):
        with open(DATABASE_FILE, "r") as f:
            return json.load(f)
    # Si el archivo no existe, empezamos todos con 0.0 €
    return {nombre: 0.0 for nombre in AMIGOS_INICIALES}

# Función para guardar los datos cuando cambien
def guardar_datos(datos):
    with open(DATABASE_FILE, "w") as f:
        json.dump(datos, f)

# 1. Configuración de la página web
st.set_page_config(page_title="Contador Mundial", page_icon="⚽", layout="centered")

st.title("⚽ Marcador de Deudas del Mundial")
st.write("Cada vez que alguien pierda una apuesta, sumamos 20 céntimos (0.20 €).")

# 2. Inicializar los datos en la memoria de la web
if "deudas" not in st.session_state:
    st.session_state.deudas = cargar_datos()

# 3. Mostrar la tabla con lo que debe cada uno
st.subheader("📊 Estado de las cuentas")

# Usamos columnas de Streamlit para que quede bonito
for nombre, total in st.session_state.deudas.items():
    col_nombre, col_dinero = st.columns([2, 1])
    col_nombre.write(f"**{nombre}**")
    col_dinero.write(f"{total:.2f} €")

st.divider()

# 4. Panel de control (botones para meter los 20 céntimos)
st.subheader("🛠️ Panel de Gestión")

# Elegir a quién le ha tocado palmar
perdedor = st.selectbox("¿Quién ha perdido la apuesta?", list(st.session_state.deudas.keys()))

col_sumar, col_restar = st.columns(2)

# Botón para sumar 20 céntimos
if col_sumar.button(f"➕ Sumar 0.20 € a {perdedor}", use_container_width=True):
    st.session_state.deudas[perdedor] += 0.20
    guardar_datos(st.session_state.deudas) # Guardamos en el archivo permanente
    st.success(f"¡Zasca! 20 céntimos más para {perdedor}.")
    st.rerun() # Recarga la página para mostrar el número nuevo

# Botón para restar 20 céntimos (por si alguien paga o te equivocas)
if col_restar.button(f"➖ Restar 0.20 € a {perdedor}", use_container_width=True):
    if st.session_state.deudas[perdedor] >= 0.20:
        st.session_state.deudas[perdedor] -= 0.20
        guardar_datos(st.session_state.deudas)
        st.warning(f"Se han restado 20 céntimos a {perdedor}.")
        st.rerun()
    else:
        st.error(f"{perdedor} ya está a cero, ¡no le quites más!")
