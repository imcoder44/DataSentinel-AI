
from src.datasentinel.services.ollama_client import OllamaClient


def test_ollama_connection():
    client = OllamaClient()

    response = client.generate_response(
        "Reply with exactly: DataSentinel AI connected successfully."
    )

    print("\nOllama response:", response)

    assert isinstance(response, str)
    assert len(response.strip()) > 0
