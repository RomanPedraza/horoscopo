import os
import random
from fastmcp import FastMCP
from starlette.requests import Request
from starlette.responses import PlainTextResponse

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


@mcp.custom_route("/health", methods=["GET"])
async def health(request: Request):
    """Ruta simple para que Render compruebe que el servicio está vivo."""
    return PlainTextResponse("OK")


if __name__ == "__main__":
    en_hosting = "PORT" in os.environ                 # Render define PORT
    port = int(os.environ.get("PORT", "8000"))
    host = os.environ.get("HOST", "0.0.0.0" if en_hosting else "127.0.0.1")
    transport = os.environ.get("MCP_TRANSPORT", "http")

    mcp.run(transport=transport, host=host, port=port)
