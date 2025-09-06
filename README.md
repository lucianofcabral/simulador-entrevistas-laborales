# Simulador de Entrevistas Laborales

Una aplicación web interactiva construida con Streamlit que simula entrevistas laborales utilizando IA de Hugging Face. Ayuda a los candidatos a prepararse para entrevistas reales mediante simulaciones personalizadas.

## Características

- **Formulario personalizado**: Captura información específica del candidato
- **Entrevistador IA**: Utiliza modelos de Hugging Face para generar preguntas relevantes
- **Interfaz intuitiva**: Chat en tiempo real con interfaz amigable
- **Feedback personalizado**: Respuestas adaptadas al perfil y puesto objetivo
- **Progreso visual**: Seguimiento del avance de la entrevista

## Instalación

### Prerrequisitos
- Python 3.13+
- Token de Hugging Face (gratuito)

### Pasos de instalación

1. **Clonar o descargar el proyecto**
```bash
cd simulador
```

2. **Instalar dependencias**
```bash
uv sync
```

3. **Configurar variables de entorno**
Crear un archivo `.env` en la raíz del proyecto:
```env
HF_TOKEN=tu_token_de_hugging_face_aqui
base_api_url="https://api-inference.huggingface.co/models/"
```

Para obtener tu token de Hugging Face:
- Ve a [huggingface.co](https://huggingface.co)
- Crea una cuenta gratuita
- Ve a Settings > Access Tokens
- Crea un nuevo token

4. **Ejecutar la aplicación**
```bash
uv run streamlit run streamlit_app.py
```

## 📖 Cómo usar

1. **Completar el formulario**: Llena tus datos profesionales (nombre, puesto, experiencia, etc.)
2. **Iniciar entrevista**: El sistema generará un entrevistador personalizado
3. **Responder preguntas**: Interactúa naturalmente con el entrevistador IA
4. **Recibir feedback**: Al final obtendrás retroalimentación constructiva

## 🏗️ Arquitectura

La aplicación está diseñada de manera modular:

```
simulador/
├── streamlit_app.py      # Aplicación principal
├── config.py             # Configuraciones y constantes
├── hf_client.py          # Cliente de Hugging Face API
├── simulador.py          # Lógica del simulador
├── ui_components.py      # Componentes de UI
├── .env                  # Variables de entorno
└── requirements.txt      # Dependencias
```

### Módulos principales

- **`config.py`**: Configuraciones centralizadas y constantes
- **`hf_client.py`**: Manejo de la API de Hugging Face
- **`simulador.py`**: Lógica principal del simulador de entrevistas
- **`ui_components.py`**: Componentes reutilizables de la interfaz
- **`streamlit_app.py`**: Aplicación principal que integra todo

## 🔧 Configuración

### Variables de entorno (`.env`)
```env
HF_TOKEN=hf_xxxxxxxxxxxxx  # Tu token de Hugging Face
base_api_url="https://api-inference.huggingface.co/models/"
```

### Personalización

Puedes modificar fácilmente:
- **Sectores disponibles**: Edita `SECTORES` en `config.py`
- **Niveles de puesto**: Modifica `NIVELES_PUESTO` en `config.py`
- **Número de preguntas**: Cambia `max_preguntas` en `simulador.py`
- **Modelo de IA**: Modifica `DEFAULT_MODEL` en `config.py`

## 🎛️ Características técnicas

- **Framework**: Streamlit para la interfaz web
- **IA**: Hugging Face Inference API
- **Modelo por defecto**: microsoft/DialoGPT-medium
- **Estado de sesión**: Manejo persistente durante la sesión
- **Modularidad**: Arquitectura limpia y mantenible

## 🤝 Contribuir

Las contribuciones son bienvenidas. Para contribuir:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ve el archivo `LICENSE` para más detalles.

## 🆘 Soporte

Si tienes problemas:

1. **Token no configurado**: Asegúrate de tener el archivo `.env` con tu token válido
2. **Error de API**: Verifica que tu token de Hugging Face sea válido
3. **Problemas de conexión**: Revisa tu conexión a internet

Para más ayuda, abre un issue en el repositorio.