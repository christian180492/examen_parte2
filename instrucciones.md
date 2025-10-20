# Introducción
Este documento detalla como instalar las dependencias necesarias para que todo funcione correctamente.
Además las instrucciones de uso.

# Instalación de dependencias
Las partes de este proyecto son:
1. Python versión >= 3.11
2. Sistema agentico, SDK OpenAI
3. MCP Composer, SDK IBM
4. Servidores MCP, SDK Anthropic

## Sistema agentico, SDK OpenAI
Estamos usando el SDK `openai-agents-python` que de manera bien simple, nos permite conectarnos a cualquier proveedore de grandes modelos de lenguaje como Google (Gemini), OpenAI (GPT-5), Anthropic (CLaude), Mistral (Mixtral), etc. Además permite la definición de tools, y comunicación entre agentes de ser necesario.

### Dependencias necesarias para `openai-agents-python`
1. Instalación del creador de agentes.
```bash
pip install openai-agents
```

2. Instalación de LiteLLM para conexión con múltiples proveedores de LLMs.
```bash
pip install "openai-agents[litellm]"
```

## MCP Composer, SDK IBM
Herramienta que nos permite orquestar servidores MCP para que el Agente o modelo de lenguaje pueda acceder a los servidores MCP de manera eficiente y sin saturar la ventana de contexto de los mismos. Principalmente útil cuando se cuentan con una excesiva cantidad de funciones, códigos a ejecutar o conexiones API o endpoints de las APIs, cada uno con sus descripciones, maneras de uso, variables, ejemplos de entradas y salidas.
Esta herramienta provee solo lo necesario a cada agente sin saturar su ventana de contexto.

### Dependencias necesarias para `mcp-composer`

```bash
pip install mcp-composer
```

```bash 
pip install uv
```

## Servidores MCP, SDK Anthropic
Herramienta para la creación de servidores MCP creada por Anthropic. Permite montar servidores de Propts, de recursos, además de la ejecución de código puro y de conexiones API solicitadas por el LLM.

```bash
pip install "mcp[cli]"
```

```bash
pip install matplotlib
```

## Estructura del proyecto
Este proyecto consta de dos partes principales:
- **Parte 1**: Servidor de prompts y herramientas para evaluación
- **Parte 2**: Agente de cancelaciones de vuelos con MCP

## Ejecución paso a paso

### Terminal 1: Iniciar la API Mock de aerolínea (Parte 2)
```bash
cd "Parte 2"
python mock_api/mock_airline_api.py
```
**Puerto**: 8000  
**Descripción**: API simulada que maneja el estado de vuelos, búsqueda de alternativas y nuevas reservas.

### Terminal 2: Iniciar el servidor MCP de vuelos (Parte 2)
```bash
cd "Parte 2"
python herramientas_mcp/servidor_vuelos_mcp.py
```
**Puerto**: 9003  
**Descripción**: Servidor MCP que expone herramientas para verificar vuelos, buscar alternativas y hacer reservas.

### Terminal 3: Iniciar el MCP Composer (Parte 2)
```bash
cd "Parte 2"
export SERVER_CONFIG_FILE_PATH=$(pwd)/config/servidores_miembro.json
uv run mcp-composer --mode http --port 9000
```
**Puerto**: 9000  
**Descripción**: Compositor MCP que coordina los diferentes servidores MCP según la configuración.

### Terminal 4: Ejecutar el agente de cancelaciones (Parte 2)
```bash
cd "Parte 2"
python main.py
```
**Descripción**: Agente principal que simula un evento de cancelación de vuelo y gestiona la conversación proactiva con el usuario.

## Servidores para Parte 1 (si es necesario)

### Terminal 5: Servidor de herramientas (Parte 1)
```bash
cd "Parte 1"
python tools_server/main.py
```
**Descripción**: Servidor de herramientas para la evaluación de prompts.

### Terminal 6: Servidor de prompts (Parte 1)
```bash
cd "Parte 1"
python prompt_server/main.py
```
**Descripción**: Servidor que maneja los prompts del sistema.

## Orden de ejecución recomendado
1. **Terminal 1**: API Mock (puerto 8000)
2. **Terminal 2**: Servidor MCP vuelos (puerto 9003)  
3. **Terminal 3**: MCP Composer (puerto 9000)
4. **Terminal 4**: Agente principal

## Notas importantes
- Asegúrate de tener instaladas todas las dependencias antes de ejecutar
- Los puertos 8000, 9000 y 9003 deben estar disponibles
- Las variables de entorno para APIs están configuradas en `Parte 2/agente/config.py`
- El archivo de configuración de servidores MCP está en `Parte 2/config/servidores_miembro.json`                                                                                                     