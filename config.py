"""
Configuración de la aplicación
"""
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

# Configuración de Hugging Face
HF_TOKEN = os.getenv("HF_TOKEN")
BASE_API_URL = os.getenv("base_api_url", "https://api-inference.huggingface.co/models/")

# Modelo por defecto para el chat - Puedes cambiarlo por el que prefieras
DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "HuggingFaceTB/SmolLM3-3B")

# Modelos disponibles para seleccionar
MODELOS_DISPONIBLES = {
    "HuggingFaceTB/SmolLM3-3B": "SmolLM3 3B (Recomendado)",
    "HuggingFaceTB/SmolLM3-1.7B": "SmolLM3 1.7B (Más rápido)",
    "meta-llama/Llama-3.2-3B-Instruct": "Llama 3.2 3B Instruct",
    "meta-llama/Llama-3.2-1B-Instruct": "Llama 3.2 1B (Rápido)",
    "microsoft/DialoGPT-medium": "DialoGPT Medium",
    "mistralai/Mistral-7B-Instruct-v0.3": "Mistral 7B Instruct"
}

# Configuración de la aplicación
APP_TITLE = "🎯 Simulador de Entrevistas Laborales"
APP_DESCRIPTION = """
Esta aplicación te ayuda a prepararte para entrevistas laborales mediante simulaciones realistas.
Completa tus datos y comienza a practicar con nuestro entrevistador virtual.
"""

# Campos del formulario
FORM_FIELDS = {
    "nombre": "Nombre completo",
    "puesto": "Puesto al que aplicas",
    "empresa": "Empresa objetivo",
    "experiencia": "Años de experiencia",
    "sector": "Sector/Industria",
    "habilidades": "Habilidades principales",
    "nivel": "Nivel del puesto"
}

NIVELES_PUESTO = ["Trainee/Junior", "Mid-level", "Senior", "Lead/Manager", "Director/C-Level"]

SECTORES = [
    "Tecnología", "Finanzas", "Salud", "Educación", "Marketing",
    "Ventas", "Recursos Humanos", "Consultoría", "Manufactura", "Otro"
]
