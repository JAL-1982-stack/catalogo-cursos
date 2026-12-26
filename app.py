import streamlit as st
import urllib.parse

st.set_page_config(page_title="Centro Técnico Viky", page_icon="✂️")

st.image("logo_viky.png", width=150)
st.title(" CENTRO TECNICO VIKY")
st.subheader("🎓Cursos habilitados")
st.write("Selecciona un curso para consultar su matrícula, mensualidad, duración y detalles.")

# Diccionario con tus cursos reales
cursos = {
    "Corte y Barbería Masculino": {
        "matricula": "Gs. 150.000",
        "mensualidad": "Gs. 250.000",
        "duracion": "6 meses",
        "certificado": "Gs. 250.000",
        "descripcion": "Corte clásico y moderno, perfilado de cejas y barba."
    },
    "Manicura": {
        "matricula": "Gs. 150.000",
        "mensualidad": "Gs. 400.000",
        "duracion": "6 meses",
        "certificado": "Gs. 250.000",
        "inicio de clase": "17/02/2027",
        "días de clases": "miércoles",
        "descripcion": "Técnica en esmaltado semipermanente, Softgel, polygel, acrilica, anatomía de las uñas y bioseguridad e higiene profesional."
    },
    "Pedicura": {
        "matricula": "Gs. 250.000",
        "mensualidad": "Gs. 400.000",
        "duracion": "4 meses",
        "certificado": "Gs. 250.000",
        "inicio de clase": "20/01/2027",
        "días de clases": "miércoles",
        "descripcion": "Anatomía básica del pie y la uña, bioseguridad e higiene profesional, spa de pie, masaje podal, uso de óleos, extraccion de uñas encarnadas sin grado, cuidado y tratamiento estético de callosidades, podología preventiva."
    },
    "Colorimetría Capilar": {
        "matricula": "Gs. 200.000",
        "mensualidad": "Gs. 350.000",
        "duracion": "7 meses",
        "certificado": "A consultar",
        "descripcion": "Teórica y práctica."
    },
    "Masterado en Colorimetría Capilar": {
        "matricula": "Gs. 200.000",
        "mensualidad": "Gs. 400.000",
        "duracion": "6 meses",
        "certificado": "A consultar",
        "descripcion": "Teoría y práctica avanzada."
    },
    "Peluquería Inicial Femenina": {
        "matricula": "Gs. 150.000",
        "mensualidad": "Gs. 250.000",
        "duracion": "6 meses",
        "certificado": "Gs. 250.000",
        "descripcion": "Bioseguridad, ética y estación de trabajo, tricología y cuidado del cabello, usos de herramientas, técnica de peinados, corte, atención al clientes.."
    },
    "Peluquería Avanzada (Perfeccionamiento)": {
        "matricula": "Gs. 150.000",
        "mensualidad": "Gs. 300.000",
        "duracion": "6 meses",
        "certificado": "Gs. 250.000",
        "descripcion": "Bioseguridad, ética y estación de trabajo, tratamientos capilar, técnica de peinados, atención al clientes."
    }
}

# Menú desplegable
curso_elegido = st.selectbox("Elige un curso de la lista:", list(cursos.keys()))
datos = cursos[curso_elegido]

st.divider()
st.subheader(f"✨ {curso_elegido}")
st.write(f"*Descripción:* {datos['descripcion']}")

# Tarjetas con los costos y duración
col1, col2 = st.columns(2)
with col1:
    st.info(f"*Matrícula*\n\n{datos['matricula']}")
    st.warning(f"*Duración*\n\n{datos['duracion']}")
    if "inicio de clase" in datos:
        st.info(f"**Inicio de clase**\n\n{datos['inicio de clase']}")
with col2:
    st.success(f"*Mensualidad*\n\n{datos['mensualidad']}")
    st.error(f"*Certificado*\n\n{datos['certificado']}")
    if "días de clases" in datos:
       st.success(f"**Días de clase**\n\n{datos['días de clases']}")
st.divider()

# Configuración del botón de WhatsApp (REEMPLAZA CON TU NÚMERO)
telefono = "595983962120"
mensaje = f"Hola! Me interesa el curso de {curso_elegido} y quisiera más información para inscribirme."
mensaje_codificado = urllib.parse.quote(mensaje)
enlace_whatsapp = f"https://wa.me/{telefono}?text={mensaje_codificado}"

st.link_button("📲 Consultar o inscribirme por WhatsApp", enlace_whatsapp, type="primary", use_container_width=True)