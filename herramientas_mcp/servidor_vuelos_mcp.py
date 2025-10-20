from mcp.server.fastmcp import FastMCP
from pydantic import Field
from typing import Dict, List, Any
import httpx

# URL base de nuestra API Mock. En un entorno real, apuntaría a la API de producción.
API_BASE_URL = "http://localhost:8000"

mcp_vuelos = FastMCP(name="ServidorDeVuelos", host="0.0.0.0", port=9003)

@mcp_vuelos.tool(
    "verificar_estado_vuelo",
    description="Verifica el estado actual de un vuelo específico usando su número de identificación."
)
async def verificar_estado_vuelo(
    numero_vuelo: str = Field(description="El número de vuelo a verificar, por ejemplo, 'UA123'.")
) -> Dict[str, Any]:
    """Llama a la API de la aerolínea para obtener el estado de un vuelo."""
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{API_BASE_URL}/flights/{numero_vuelo}/status")
            response.raise_for_status()  # Lanza una excepción para respuestas 4xx/5xx
            return {"exito": True, "datos": response.json()}
    except httpx.HTTPStatusError as e:
        return {"exito": False, "error": f"Error de API: {e.response.status_code}", "detalle": e.response.json()}
    except Exception as e:
        return {"exito": False, "error": f"Error inesperado: {str(e)}"}

@mcp_vuelos.tool(
    "encontrar_vuelos_alternativos",
    description="Busca vuelos alternativos disponibles para una ruta y fecha específicas."
)
async def encontrar_vuelos_alternativos(
    origen: str = Field(description="El código IATA del aeropuerto de origen, ej. 'SFO'."),
    destino: str = Field(description="El código IATA del aeropuerto de destino, ej. 'JFK'."),
    fecha: str = Field(description="La fecha del vuelo en formato YYYY-MM-DD.")
) -> Dict[str, Any]:
    """Llama a la API para encontrar vuelos alternativos."""
    params = {"origen": origen, "destino": destino, "fecha": fecha}
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{API_BASE_URL}/flights/search", params=params)
            response.raise_for_status()
            return {"exito": True, "vuelos_alternativos": response.json()}
    except httpx.HTTPStatusError as e:
        return {"exito": False, "error": f"Error de API: {e.response.status_code}", "detalle": e.response.json()}
    except Exception as e:
        return {"exito": False, "error": f"Error inesperado: {str(e)}"}

@mcp_vuelos.tool(
    "realizar_nueva_reserva",
    description="Confirma y realiza una nueva reserva para un pasajero en un vuelo alternativo."
)
async def realizar_nueva_reserva(
    id_usuario: str = Field(description="El identificador único del usuario."),
    numero_vuelo_original: str = Field(description="El número del vuelo que fue cancelado."),
    nuevo_numero_vuelo: str = Field(description="El número del nuevo vuelo elegido por el pasajero.")
) -> Dict[str, Any]:
    """Llama a la API para crear una nueva reserva."""
    payload = {
        "id_usuario": id_usuario,
        "numero_vuelo_original": numero_vuelo_original,
        "nuevo_numero_vuelo": nuevo_numero_vuelo
    }
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(f"{API_BASE_URL}/bookings", json=payload)
            response.raise_for_status()
            return {"exito": True, "confirmacion": response.json()}
    except httpx.HTTPStatusError as e:
        return {"exito": False, "error": f"Error de API: {e.response.status_code}", "detalle": e.response.json()}
    except Exception as e:
        return {"exito": False, "error": f"Error inesperado: {str(e)}"}

if __name__ == "__main__":
    mcp_vuelos.run(transport="streamable-http")