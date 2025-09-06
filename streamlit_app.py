"""
Aplicación principal del Simulador de Entrevistas Laborales
"""
import streamlit as st
from simulador import EntrevistaSimulador
from ui_components import (
    mostrar_header,
    mostrar_formulario_usuario,
    mostrar_mensaje_chat,
    mostrar_progreso,
    mostrar_sidebar_info,
    mostrar_configuracion_api,
    mostrar_mensaje_finalizado
)

def main():
    """
    Función principal de la aplicación
    """
    # Configurar la página
    mostrar_header()

    # Mostrar configuración de API en sidebar y obtener modelo seleccionado
    modelo_seleccionado = mostrar_configuracion_api()

    # Inicializar el estado de la sesión
    if "simulador" not in st.session_state or st.session_state.get("modelo_anterior") != modelo_seleccionado:
        st.session_state.simulador = EntrevistaSimulador(modelo=modelo_seleccionado)
        st.session_state.modelo_anterior = modelo_seleccionado

    if "datos_usuario" not in st.session_state:
        st.session_state.datos_usuario = None

    if "entrevista_iniciada" not in st.session_state:
        st.session_state.entrevista_iniciada = False

    if "historial_mensajes" not in st.session_state:
        st.session_state.historial_mensajes = []

    # Verificar configuración de API
    if not st.session_state.simulador.hf_client.is_configured():
        st.error("⚠️ No se ha configurado el token de Hugging Face. Revisa el archivo .env")
        st.stop()    # Flujo principal de la aplicación
    if not st.session_state.datos_usuario:
        # Mostrar formulario para capturar datos del usuario
        datos = mostrar_formulario_usuario()
        if datos:
            st.session_state.datos_usuario = datos
            st.session_state.simulador.configurar_usuario(datos)
            st.rerun()

    elif not st.session_state.entrevista_iniciada:
        # Mostrar información del usuario y comenzar entrevista
        mostrar_sidebar_info(st.session_state.datos_usuario)

        with st.spinner("Preparando tu entrevista personalizada..."):
            mensaje_inicial = st.session_state.simulador.iniciar_entrevista()
            st.session_state.historial_mensajes.append({
                "role": "entrevistador",
                "message": mensaje_inicial
            })
            st.session_state.entrevista_iniciada = True

        st.rerun()

    else:
        # Mostrar interfaz de chat activa
        mostrar_sidebar_info(st.session_state.datos_usuario)
        mostrar_progreso(st.session_state.simulador.obtener_progreso())

        # Verificar si la entrevista ha terminado
        if st.session_state.simulador.es_entrevista_completa():
            st.subheader("💬 Historial de la Entrevista")

            # Mostrar historial completo
            for mensaje in st.session_state.historial_mensajes:
                mostrar_mensaje_chat(mensaje["role"], mensaje["message"])

            # Mostrar mensaje de finalización
            mostrar_mensaje_finalizado()

        else:
            # Mostrar chat activo
            st.subheader("💬 Entrevista en Progreso")

            # Mostrar historial de mensajes
            for mensaje in st.session_state.historial_mensajes:
                mostrar_mensaje_chat(mensaje["role"], mensaje["message"])

            # Input para respuesta del usuario
            respuesta_usuario = st.chat_input("Escribe tu respuesta aquí...")

            if respuesta_usuario:
                # Agregar respuesta del usuario al historial
                st.session_state.historial_mensajes.append({
                    "role": "usuario",
                    "message": respuesta_usuario
                })

                # Mostrar respuesta del usuario inmediatamente
                mostrar_mensaje_chat("usuario", respuesta_usuario)

                # Generar respuesta del entrevistador
                with st.spinner("El entrevistador está pensando..."):
                    respuesta_entrevistador = st.session_state.simulador.procesar_respuesta_usuario(respuesta_usuario)

                    # Agregar respuesta del entrevistador al historial
                    st.session_state.historial_mensajes.append({
                        "role": "entrevistador",
                        "message": respuesta_entrevistador
                    })

                # Recargar para mostrar la nueva respuesta
                st.rerun()

if __name__ == "__main__":
    main()
