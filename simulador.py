"""
Lógica del simulador de entrevistas
"""

from typing import Dict
from hf_client import HuggingFaceClient


class EntrevistaSimulador:
    def __init__(self, modelo=None):
        self.hf_client = HuggingFaceClient()
        self.modelo = modelo  # Modelo específico a usar
        self.historial_conversacion = []
        self.datos_usuario = {}
        self.preguntas_realizadas = 0
        self.max_preguntas = 5

    def configurar_usuario(self, datos: Dict[str, str]):
        """
        Configura los datos del usuario para personalizar la entrevista
        """
        self.datos_usuario = datos
        self.historial_conversacion = []
        self.preguntas_realizadas = 0

    def generar_prompt_inicial(self) -> str:
        """
        Genera el prompt inicial para el entrevistador
        """
        prompt = f"""Eres un entrevistador profesional experto y empático (Hablas español).
        Vas a entrevistar a {self.datos_usuario.get("nombre", "un candidato")} para el puesto de
        {self.datos_usuario.get("puesto", "un puesto")} en {self.datos_usuario.get("empresa", "una empresa")}.
        El candidato tiene {self.datos_usuario.get("experiencia", "0")} años de experiencia en el sector de
        {self.datos_usuario.get("sector", "tecnología")} y sus habilidades principales son:
        {self.datos_usuario.get("habilidades", "no especificadas")}.
        Comportamiento esperado:
            - Habla español.
            - Sé profesional pero amigable
            - Haz preguntas relevantes al puesto y experiencia
            - Da retroalimentación constructiva
            - Mantén un tono conversacional
            - Haz una pregunta a la vez

        Comienza la entrevista con una pregunta de presentación personal apropiada para el
        nivel {self.datos_usuario.get("nivel", "junior")}."""

        return prompt

    def procesar_respuesta_usuario(self, respuesta_usuario: str) -> str:
        """
        Procesa la respuesta del usuario y genera la siguiente pregunta del entrevistador
        """
        self.historial_conversacion.append(f"Candidato: {respuesta_usuario}")
        contexto = "\n".join(self.historial_conversacion[-3:])
        self.preguntas_realizadas += 1
        if self.preguntas_realizadas >= self.max_preguntas:
            prompt = f"""
            Basándote en esta conversación de entrevista:
                {contexto}

            Como entrevistador, proporciona un cierre profesional de la entrevista y un breve
            feedback constructivo sobre el desempeño del candidato. Mantén un tono positivo y profesional."""
        else:
            prompt = f"""Conversación de entrevista actual:
                {contexto}

            Como entrevistador profesional para el puesto de {self.datos_usuario.get("puesto", "")},
            responde a la última respuesta del candidato y haz la siguiente pregunta relevante.
            Sé específico y mantén la conversación enfocada en evaluar las competencias del candidato."""

        respuesta_entrevistador = self.hf_client.generate_response(
            prompt, model=self.modelo
        )

        if respuesta_entrevistador:
            self.historial_conversacion.append(
                f"Entrevistador: {respuesta_entrevistador}"
            )

        return (
            respuesta_entrevistador
            or "Lo siento, hubo un problema generando la respuesta."
        )

    def iniciar_entrevista(self) -> str:
        """
        Inicia la entrevista con el saludo y primera pregunta
        """
        prompt_inicial = self.generar_prompt_inicial()
        respuesta = self.hf_client.generate_response(
            prompt_inicial, model=self.modelo
        )

        if respuesta:
            self.historial_conversacion.append(f"Entrevistador: {respuesta}")
            return respuesta
        else:
            return "¡Hola! Soy tu entrevistador virtual. Cuéntame un poco sobre ti y por qué te interesa este puesto."

    def es_entrevista_completa(self) -> bool:
        """
        Verifica si la entrevista ha llegado a su fin
        """
        return self.preguntas_realizadas >= self.max_preguntas

    def obtener_progreso(self) -> str:
        """
        Retorna el progreso actual de la entrevista
        """
        return f"Pregunta {self.preguntas_realizadas} de {self.max_preguntas}"
