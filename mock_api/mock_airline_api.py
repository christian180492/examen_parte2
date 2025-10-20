from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import random
from typing import List

app = FastAPI(
    title="Mock VuelaConNosotros API",
    description="API simulada para gestionar vuelos y reservas."
)

# --- Modelos de Datos (Pydantic) ---
class BookingRequest(BaseModel):
    id_usuario: str
    numero_vuelo_original: str
    nuevo_numero_vuelo: str

class FlightStatus(BaseModel):
    numero_vuelo: str
    estado: str
    motivo: str = None

class AlternativeFlight(BaseModel):
    numero_vuelo: str
    hora_salida: str
    hora_llegada: str
    disponibilidad: str

# --- Endpoints de la API ---

@app.get("/flights/{flight_number}/status", response_model=FlightStatus)
async def get_flight_status(flight_number: str):
    """Obtiene el estado de un vuelo específico."""
    if flight_number == "UA123":
        return {
            "numero_vuelo": flight_number,
            "estado": "Cancelado",
            "motivo": "Condiciones meteorológicas adversas"
        }
    return {"numero_vuelo": flight_number, "estado": "A tiempo"}

@app.get("/flights/search", response_model=List[AlternativeFlight])
async def search_alternative_flights(origen: str, destino: str, fecha: str):
    """Busca vuelos alternativos. Los parámetros son para simulación."""
    if not all([origen, destino, fecha]):
        raise HTTPException(status_code=400, detail="Origen, destino y fecha son requeridos.")
    
    return [
        {
            "numero_vuelo": "UA456",
            "hora_salida": "14:00",
            "hora_llegada": "17:30",
            "disponibilidad": "Alta"
        },
        {
            "numero_vuelo": "AA789",
            "hora_salida": "16:30",
            "hora_llegada": "20:00",
            "disponibilidad": "Media"
        },
        {
            "numero_vuelo": "DL101",
            "hora_salida": "19:00",
            "hora_llegada": "22:30",
            "disponibilidad": "Baja"
        }
    ]

@app.post("/bookings")
async def create_booking(request: BookingRequest):
    """Crea una nueva reserva para un pasajero."""
    codigo_reserva = f"NUEVA-{random.randint(10000, 99999)}"
    return {
        "exito": True,
        "mensaje": "La reserva se ha realizado con éxito.",
        "id_usuario": request.id_usuario,
        "nuevo_numero_vuelo": request.nuevo_numero_vuelo,
        "codigo_reserva": codigo_reserva,
        "detalles": "Se ha enviado un correo de confirmación al pasajero."
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)