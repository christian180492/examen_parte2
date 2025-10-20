import asyncio
from agents import Agent, Runner, SQLiteSession
from agents.mcp import MCPServerStreamableHttp
from agents.model_settings import ModelSettings
from .manejo_estado import ManejoEstado

# URL del MCP Composer
COMPOSER_URL = "http://127.0.0.1:9000/mcp"

async def iniciar_conversacion_cancelacion(id_usuario: str, contexto_inicial: dict):
    """
    Inicia y gestiona una conversación proactiva con un usuario
    sobre la cancelación de su vuelo.
    """
    print(f"Estableciendo conexión con el MCP Composer en {COMPOSER_URL}...")
    
    async with MCPServerStreamableHttp(
        name="VuelaConNosotrosComposer",
        params={"url": COMPOSER_URL, "timeout": 1800}
    ) as mcp_composer_server:
        
        print(f"✅ Conexión exitosa al MCP Composer.")
        
        # Gestor de estado para la conversación
        estado_conversacion = ManejoEstado(contexto_inicial)
        
        # Sesión para persistir el historial de la conversación
        session = SQLiteSession(id_usuario, "conversations.db")

        agent_cancelaciones = Agent(
            name="Asistente VuelaConNosotros",
            instructions=(
                "Eres un asistente proactivo de la aerolínea 'VuelaConNosotros'. "
                "Tu misión es contactar a los pasajeros cuyo vuelo ha sido cancelado, "
                "informarles de la situación con empatía y guiarlos eficientemente para encontrar y reservar un vuelo alternativo. "
                "Mantén el control de la conversación y enfócate en resolver el problema. "
                "Usa el estado de la conversación para saber en qué paso del proceso te encuentras."
                "Si el cliente confirma, debes decir 'He confirmado tu nueva reserva. ¡Gracias por volar con nosotros!'."
            ),
            mcp_servers=[mcp_composer_server],
            model_settings=ModelSettings(tool_choice="auto"),
            model="gpt-5" # Usamos un modelo más avanzado para mejor razonamiento conversacional
        )
        
        # Mensaje inicial proactivo del agente
        vuelo_info = estado_conversacion.get("vuelo_info")
        mensaje_inicial = (
            f"Hola {estado_conversacion.get('nombre_usuario')}, te contacto de la aerolínea 'VuelaConNosotros' "
            f"en relación a tu vuelo {vuelo_info['numero_vuelo']} de {vuelo_info['origen']} a {vuelo_info['destino']}. "
            "Tengo una actualización importante. ¿Estás disponible para hablar sobre esto?"
        )
        
        print("-" * 50)
        print(f"🤖 Asistente: {mensaje_inicial}")
        estado_conversacion.actualizar_estado("usuario_contactado", True)
        # print(f" Muevo el estado a: {estado_conversacion.estado}")
        print("-" * 50)

        # Bucle de chat interactivo
        while not estado_conversacion.get("reserva_confirmada"):
            try:
                user_input = await asyncio.to_thread(input, f"\n👤 {estado_conversacion.get('nombre_usuario')}: ")
                
                if user_input.strip().lower() in ['-quit', '-exit']:
                    print("Conversación terminada por el usuario.")
                    break
                
                if user_input:
                    # El Runner gestiona la ejecución y el uso de herramientas
                    # Pasamos el estado actual en el contexto para que el agente lo conozca
                    contexto_prompt = f"Estado actual de la conversación: {estado_conversacion.estado}\n\nMensaje del usuario: {user_input}"
                    
                    result = await Runner.run(agent_cancelaciones, contexto_prompt, session=session)
                    
                    # Simulación de actualización de estado basada en la respuesta del agente
                    # En un sistema más complejo, esto podría ser una llamada a una función que analiza el resultado
                    if "opciones" in result.final_output.lower():
                         estado_conversacion.actualizar_estado("opciones_ofrecidas", True)
                        #  print(f" Muevo el estado a: {estado_conversacion.estado}")
                    if "he confirmado tu nueva reserva" in result.final_output.lower():
                         estado_conversacion.actualizar_estado("reserva_confirmada", True)
                        #  print(f" Muevo el estado a: {estado_conversacion.estado}")

                    print(f"\n🤖 Asistente: {result.final_output}")

            except (KeyboardInterrupt, EOFError):
                print("\nConversación interrumpida.")
                break
        
        if estado_conversacion.get("reserva_confirmada"):
            print("\n✅ Problema resuelto. Cerrando conversación.")