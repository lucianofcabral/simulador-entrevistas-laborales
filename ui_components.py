"""
Componentes de la interfaz de usuario con Streamlit
"""
import streamlit as st
from typing import Dict
from config import NIVELES_PUESTO, SECTORES, MODELOS_DISPONIBLES, DEFAULT_MODEL

def mostrar_header():
    """
    Muestra el encabezado de la aplicación
    """
    st.set_page_config(
        page_title="Simulador de Entrevistas",
        page_icon="🎯",
        layout="wide"
    )

    st.title("🎯 Simulador de Entrevistas Laborales")
    st.markdown("""
    Esta aplicación te ayuda a prepararte para entrevistas laborales mediante simulaciones realistas.
    Completa tus datos y comienza a practicar con nuestro entrevistador virtual.
    """)

def mostrar_formulario_usuario() -> Dict[str, str]:
    """
    Muestra el formulario para capturar datos del usuario
    """
    st.subheader("📝 Información del Candidato")

    with st.form("formulario_datos_usuario"):
        col1, col2 = st.columns(2)

        with col1:
            nombre = st.text_input("Nombre completo *", placeholder="Ej: Juan Pérez")
            puesto = st.text_input("Puesto al que aplicas *", placeholder="Ej: Desarrollador Frontend")
            empresa = st.text_input("Empresa objetivo", placeholder="Ej: TechCorp")
            experiencia = st.number_input("Años de experiencia", min_value=0, max_value=50, value=2)

        with col2:
            sector = st.selectbox("Sector/Industria *", SECTORES)
            nivel = st.selectbox("Nivel del puesto *", NIVELES_PUESTO)
            habilidades = st.text_area("Habilidades principales *",
                                     placeholder="Ej: Python, JavaScript, React, Trabajo en equipo",
                                     height=100)

        # Botón de envío
        submitted = st.form_submit_button("🚀 Comenzar Entrevista", type="primary")

        if submitted:
            # Validar campos requeridos
            if not nombre or not puesto or not sector or not habilidades:
                st.error("⚠️ Por favor completa todos los campos marcados con *")
                return None

            return {
                "nombre": nombre,
                "puesto": puesto,
                "empresa": empresa or "la empresa",
                "experiencia": str(experiencia),
                "sector": sector,
                "nivel": nivel,
                "habilidades": habilidades
            }

    return None

def mostrar_chat_interfaz():
    """
    Muestra la interfaz del chat de entrevista
    """
    st.subheader("💬 Entrevista en Progreso")

    # Contenedor para el historial del chat
    chat_container = st.container()

    return chat_container

def mostrar_mensaje_chat(role: str, message: str):
    """
    Muestra un mensaje en el chat
    """
    if role == "entrevistador":
        with st.chat_message("assistant", avatar="👨‍💼"):
            st.write(message)
    else:
        with st.chat_message("user", avatar="👤"):
            st.write(message)

def mostrar_progreso(progreso: str):
    """
    Muestra el progreso de la entrevista
    """
    st.sidebar.info(f"📊 {progreso}")

def mostrar_sidebar_info(datos_usuario: Dict[str, str]):
    """
    Muestra información del usuario en la sidebar
    """
    st.sidebar.header("👤 Tu Perfil")
    st.sidebar.write(f"**Nombre:** {datos_usuario['nombre']}")
    st.sidebar.write(f"**Puesto:** {datos_usuario['puesto']}")
    st.sidebar.write(f"**Empresa:** {datos_usuario['empresa']}")
    st.sidebar.write(f"**Experiencia:** {datos_usuario['experiencia']} años")
    st.sidebar.write(f"**Sector:** {datos_usuario['sector']}")
    st.sidebar.write(f"**Nivel:** {datos_usuario['nivel']}")

    st.sidebar.header("💡 Consejos")
    st.sidebar.markdown("""
    - Sé específico en tus respuestas
    - Usa ejemplos concretos
    - Mantén una actitud positiva
    - Tómate tu tiempo para pensar
    """)

def mostrar_configuracion_api():
    """
    Muestra información sobre la configuración de la API
    """
    st.sidebar.header("🔧 Configuración")

    # Verificar si el token está configurado
    from hf_client import HuggingFaceClient
    client = HuggingFaceClient()

    if client.is_configured():
        st.sidebar.success("✅ API de Hugging Face configurada")

        # Selector de modelo
        st.sidebar.subheader("🤖 Modelo de IA")
        modelo_seleccionado = st.sidebar.selectbox(
            "Selecciona el modelo:",
            options=list(MODELOS_DISPONIBLES.keys()),
            format_func=lambda x: MODELOS_DISPONIBLES[x],
            index=0 if DEFAULT_MODEL not in MODELOS_DISPONIBLES else list(MODELOS_DISPONIBLES.keys()).index(DEFAULT_MODEL),
            key="modelo_seleccionado"
        )

        # Mostrar información del modelo
        st.sidebar.info(f"**Modelo actual:** {MODELOS_DISPONIBLES[modelo_seleccionado]}")

        return modelo_seleccionado
    else:
        st.sidebar.error("❌ Token de Hugging Face no configurado")
        st.sidebar.markdown("""
        Para usar esta aplicación, necesitas configurar tu token de Hugging Face en el archivo `.env`:
        ```
        HF_TOKEN=tu_token_aqui
        ```
        """)
        return None

def mostrar_mensaje_finalizado():
    """
    Muestra mensaje cuando la entrevista ha terminado
    """
    st.success("🎉 ¡Entrevista completada!")
    st.markdown("""
    **¡Felicidades!** Has completado la simulación de entrevista.

    **Próximos pasos:**
    - Revisa las respuestas del entrevistador
    - Identifica áreas de mejora
    - Practica más con diferentes perfiles
    """)

    if st.button("🔄 Nueva Entrevista"):
        # Limpiar el estado de la sesión
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()
