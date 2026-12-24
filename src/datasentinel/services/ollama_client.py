
import requests

from src.datasentinel.config import get_settings


class OllamaClient:

    def __init__(self):

        settings = get_settings()

        self.base_url = settings.ollama_base_url
        self.model = settings.ollama_model
        self.timeout = settings.ollama_timeout

        self.api_url = f"{self.base_url}/api/chat"

    def generate_response(self, prompt: str) -> str:

        payload = {
            "model": self.model,

            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            "stream": False,
            "think": False,

            "options": {
                "temperature": 0.1,
                "num_predict": 512
            }
        }

        try:

            response = requests.post(
                self.api_url,
                json=payload,
                timeout=self.timeout
            )

            response.raise_for_status()

            result = response.json()

            content = result["message"]["content"]

            if not isinstance(content, str) or not content.strip():
                raise ValueError("Ollama returned empty content")

            return content

        except requests.RequestException as error:

            raise RuntimeError(
                f"Ollama API request failed: {error}"
            ) from error

        except (ValueError, KeyError, TypeError) as error:

            raise RuntimeError(
                f"Invalid response received from Ollama: {error}"
            ) from error
