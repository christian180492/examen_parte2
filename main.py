import asyncio
from agente.agente_cancelaciones import iniciar_conversacion_cancelacion

# --- SIMULACIÓN DE EVENTO DE CANCELACIÓN ---
# En un sistema real, esta información vendría de un message broker (Kafka, RabbitMQ)
# o un sistema de monitoreo de vuelos.
evento_cancelacion = {
    "id_usuario": "user_123",
    "nombre_usuario": "Ana",
    "vuelo_info": {
        "numero_vuelo": "UA123",
        "origen": "SFO",
        "destino": "JFK",
        "fecha": "2025-10-28",
        "hora_salida_programada": "10:00"
    }
}

async def main():
    """
    Punto de entrada que simula un evento de cancelación y
    activa el agente proactivo para que contacte al usuario.
    """
    print("✈️  Sistema 'VuelaConNosotros' iniciado.")
    print("-" * 50)
    print(f"🔔 ¡NUEVO EVENTO! Vuelo {evento_cancelacion['vuelo_info']['numero_vuelo']} cancelado.")
    print(f"Iniciando contacto proactivo con el usuario {evento_cancelacion['nombre_usuario']}...")
    print("-" * 50)
    
    # Iniciar la conversación con el contexto del evento
    await iniciar_conversacion_cancelacion(
        id_usuario=evento_cancelacion["id_usuario"],
        contexto_inicial=evento_cancelacion
    )

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nCerrando aplicación.")