# Flujo Conversacional y Evolución del Agente "VuelaConNosotros"

La interacción completa entre el usuario, el agente y los sistemas de backend sigue la arquitectura definida en el siguiente diagrama. Este muestra cómo el agente proactivo inicia la comunicación, gestiona el estado de la conversación y utiliza un ecosistema de herramientas orquestado por MCP para resolver la cancelación del vuelo del pasajero.

![Arquitectura Cognitiva del Agente VuelaConNosotros](arquitectura_vuela_con_nosotros.png)

*Nota: En el diagrama se utiliza el ícono de MySQL para la base de datos de conversaciones, ya que la librería de diagramación no dispone de un ícono específico para SQLite. La implementación real del prototipo utiliza **SQLite**, como se especifica en el código y la documentación.*

---

## Escenario de Conversación: Cancelación de Vuelo

A continuación se describen dos posibles caminos para la conversación. Estos ejemplos demuestran tanto el flujo ideal como la capacidad del agente para manejar interrupciones y mantener el control del diálogo, cumpliendo con el requisito de **resiliencia**.

### Camino 1: Flujo Ideal (Happy Path)

Este escenario muestra una interacción directa y eficiente donde el usuario sigue la guía del agente.

1.  **Inicio Proactivo del Agente:**
    * `🤖 Asistente:` Hola Ana, te contacto de la aerolínea 'VuelaConNosotros' en relación a tu vuelo UA123 de SFO a JFK. Tengo una actualización importante. ¿Estás disponible para hablar sobre esto?

2.  **Confirmación y Notificación Clara:**
    * `👤 Ana:` Sí, claro. ¿Qué pasó?
    * `🤖 Asistente:` Lamento informarte que tu vuelo UA123 ha sido cancelado debido a condiciones meteorológicas adversas. Mi principal objetivo es ayudarte a encontrar una solución lo antes posible. Ya estoy buscando vuelos alternativos para ti en la misma fecha.

3.  **Presentación de Opciones Claras:**
    * `🤖 Asistente:` He encontrado algunas opciones disponibles. El vuelo UA456 sale a las 14:00 y tiene alta disponibilidad. También está el vuelo AA789 que sale a las 16:30. ¿Cuál de estas opciones te funciona mejor?

4.  **Selección del Usuario y Acción de Reserva:**
    * `👤 Ana:` El de las 14:00 está perfecto.
    * `🤖 Asistente:` ¡Excelente elección! Procederé a confirmar tu asiento en el vuelo UA456. Un momento por favor...

5.  **Confirmación Final y Cierre Empático:**
    * `🤖 Asistente:` He confirmado tu nueva reserva. ¡Gracias por volar con nosotros! En breve recibirás todos los detalles en tu correo electrónico.

### Camino 2: Flujo con Interrupción (Demostración de Resiliencia)

Este escenario muestra cómo el agente maneja una pregunta no relacionada del usuario, responde adecuadamente y reenfoca la conversación hacia el objetivo principal.

1.  **Inicio y Presentación de Opciones (igual que el anterior)...**
    * `🤖 Asistente:` ...He encontrado algunas opciones disponibles. El vuelo UA456 sale a las 14:00 y el AA789 a las 16:30. ¿Cuál prefieres?

2.  **Pregunta Fuera de Flujo por parte del Usuario:**
    * `👤 Ana:` Un momento, ¿y qué pasa con mi asiento? Yo había pagado extra por un asiento con más espacio.

3.  **Manejo de la Interrupción y Reenfoque Estratégico:**
    * `🤖 Asistente:` Entiendo perfectamente tu preocupación por el asiento. La prioridad ahora es asegurar tu lugar en un nuevo vuelo. Una vez que confirmemos la reserva, el siguiente paso será gestionar la asignación de un asiento equivalente o el reembolso correspondiente. Para poder avanzar, ¿te parece bien si primero confirmamos uno de los vuelos? ¿Cuál te conviene más, el de las 14:00 (UA456) o el de las 16:30 (AA789)?

4.  **Usuario Acepta y Vuelve al Flujo Principal:**
    * `👤 Ana:` Tienes razón. Ok, reservemos el de las 16:30.
    * `🤖 Asistente:` De acuerdo. Confirmando tu reserva en el vuelo AA789.

5.  **Confirmación Final y Cierre:**
    * `🤖 Asistente:` He confirmado tu nueva reserva. ¡Gracias por volar con nosotros! Ahora, sobre tu asiento...

---

## Evolución y Escalabilidad del Chatbot

La arquitectura seleccionada, visible en el diagrama, no solo resuelve el caso de uso actual, sino que está diseñada estratégicamente para crecer y adaptarse a futuras necesidades de "VuelaConNosotros".

* **Nuevas Herramientas y Capacidades:**
    La adición de nuevas funcionalidades es extremadamente sencilla. Para añadir capacidades como "consultar programa de lealtad" o "gestionar equipaje", simplemente se crea un nuevo `servidor_mcp_lealtad.py` con las herramientas correspondientes. Luego, se registra este nuevo servidor en el archivo `servidores_miembro.json`. El **`MCP Composer` lo descubrirá automáticamente y lo pondrá a disposición del agente**, sin necesidad de modificar una sola línea del código del agente.

* **Nuevos Agentes Especializados:**
    Se pueden desarrollar nuevos agentes para otros escenarios (ej., un `agente_ventas.py` para ofrecer ascensos de clase o un `agente_asistencia_viaje.py` para resolver dudas durante el viaje). Estos nuevos agentes pueden **reutilizar de forma selectiva las herramientas ya existentes** conectándose al mismo `MCP Composer`, lo que promueve la reutilización de código y acelera el desarrollo.

* **Escalabilidad del Ecosistema de Herramientas:**
    El **`MCP Composer` es el pilar de la escalabilidad**. A medida que la aerolínea exponga más APIs (hoteles, alquiler de autos, seguros), cada una puede ser encapsulada en su propio servidor MCP. El Composer actúa como un **gateway inteligente y unificado**, gestionando un catálogo potencialmente masivo de herramientas y exponiendo solo las relevantes para cada agente en tiempo de ejecución. Esto evita la complejidad de las integraciones punto a punto y protege la ventana de contexto de los modelos de lenguaje.

* **Mejora Continua y Gobernanza:**
    La persistencia de las conversaciones en `conversations.db` crea un activo invaluable. Estos datos pueden ser analizados para:
    1.  **Identificar patrones** y puntos de fricción en la interacción.
    2.  **Mejorar las instrucciones (`prompts`)** de los agentes para que sean más eficientes y empáticos.
    3.  **Crear conjuntos de datos de ajuste fino (fine-tuning)** para entrenar modelos de lenguaje especializados en el dominio de la aerolínea, mejorando la precisión y reduciendo costos operativos.