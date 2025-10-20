# architecture_diagram.py
from diagrams import Diagram, Cluster, Edge
from diagrams.programming.framework import FastAPI
from diagrams.programming.language import Python
from diagrams.onprem.database import MySQL
from diagrams.generic.network import Subnet
from diagrams.generic.device import Mobile

with Diagram("Arquitectura Cognitiva - VuelaConNosotros", show=False, filename="arquitectura_vuela_con_nosotros", direction="LR"):

    usuario = Mobile("Pasajero (Usuario)")

    with Cluster("Aplicación Proactiva VuelaConNosotros"):
        main_app = Python("main.py\n(Inicia Proceso)")
        agente = Python("Agente Cancelaciones\n(Lógica y Razonamiento)")
        manejo_estado = Python("Manejo de Estado")
        db = MySQL("conversations.db")

        main_app >> agente
        agente - Edge(label="mantiene contexto") - manejo_estado
        agente - Edge(label="guarda historial") - db


    with Cluster("Infraestructura de Herramientas (MCP)"):
        mcp_composer = Python("MCP Composer\n(Orquestador)")
        mcp_server_vuelos = Subnet("Servidor MCP Vuelos\n(Herramientas)")


    with Cluster("Sistemas Backend (API)"):
        mock_api = FastAPI("Mock API Aerolínea\n(Sistemas Reales)")


    usuario >> Edge(label="interactúa con") >> agente
    agente >> Edge(label="usa herramientas vía") >> mcp_composer
    mcp_composer >> Edge(label="enruta llamada a") >> mcp_server_vuelos
    mcp_server_vuelos >> Edge(label="llama a") >> mock_api