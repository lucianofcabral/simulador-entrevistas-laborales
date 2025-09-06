"""
Cliente para la API de Hugging Face usando InferenceClient
"""
from typing import Optional
from huggingface_hub import InferenceClient
from config import HF_TOKEN, DEFAULT_MODEL

class HuggingFaceClient:
    def __init__(self):
        self.token = HF_TOKEN
        self.client = InferenceClient(
            provider="hf-inference",
            api_key=self.token,
        ) if self.token else None

    def generate_response(self, prompt: str, model: str = None) -> Optional[str]:
        """
        Genera una respuesta usando el modelo de Hugging Face con InferenceClient
        """
        if not self.client:
            return "Error: Cliente de Hugging Face no configurado correctamente."

        if model is None:
            model = DEFAULT_MODEL

        try:
            completion = self.client.chat.completions.create(
                model=model,
                messages=[
                    {
                        "role": "system",
                        "content": "Eres un entrevistador profesional experto y empático. Conduce entrevistas laborales de manera profesional pero amigable."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                max_tokens=200,
                temperature=0.7
            )

            if completion.choices and len(completion.choices) > 0:
                return completion.choices[0].message.content.strip()
            else:
                return "Lo siento, no pude generar una respuesta en este momento."

        except Exception as e:
            return f"Error al generar respuesta: {str(e)}"

    def is_configured(self) -> bool:
        """
        Verifica si el cliente está configurado correctamente
        """
        return self.token is not None and self.token.strip() != "" and self.client is not None
