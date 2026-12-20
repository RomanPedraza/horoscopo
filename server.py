import os
import random
from fastmcp import FastMCP

mcp = FastMCP("ServidorMCPHoroscopo")


@mcp.tool
def obtener_horoscopo(sign: str) -> str:
    """Devuelve un horóscopo simple para un signo del zodiaco."""
    predictions = [
        "Hoy es un buen día para nuevas oportunidades.",
        "Mantén la calma, se acerca una buena noticia.",
        "Confía en tus instintos y sigue adelante.",
        "Podrías recibir ayuda inesperada de alguien cercano.",
    ]
    return f"El horóscopo de hoy para {sign.capitalize()} dice que {random.choice(predictions)}"


if __name__ == "__main__":
    # Configuración por variables de entorno, con valores por defecto
    host = os.environ.get("HOST", "127.0.0.1")        # en un hosting: HOST=0.0.0.0
    port = int(os.environ.get("PORT", "8000"))        # los hostings suelen definir PORT
    transport = os.environ.get("MCP_TRANSPORT", "http")  # "http" (recomendado) o "sse"

    mcp.run(transport=transport, host=host, port=port)
