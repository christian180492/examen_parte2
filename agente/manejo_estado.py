class ManejoEstado:
    """
    Una clase simple para gestionar el estado de la conversación de cancelación.
    Ayuda al agente a saber en qué punto del flujo se encuentra.
    """
    def __init__(self, contexto_inicial: dict):
        self.estado = {
            "id_usuario": contexto_inicial.get("id_usuario"),
            "nombre_usuario": contexto_inicial.get("nombre_usuario"),
            "vuelo_info": contexto_inicial.get("vuelo_info"),
            "usuario_contactado": False,
            "opciones_ofrecidas": False,
            "opcion_elegida": None,
            "reserva_confirmada": False,
        }

    def actualizar_estado(self, clave: str, valor):
        """Actualiza un valor en el diccionario de estado."""
        if clave in self.estado:
            self.estado[clave] = valor
        else:
            raise KeyError(f"La clave '{clave}' no es válida para el estado.")
        print(f"DEBUG: Estado actualizado -> {self.estado}") # Descomentar para depuración

    def get(self, clave: str):
        """Obtiene un valor del diccionario de estado."""
        return self.estado.get(clave)

    def __str__(self):
        """Representación en string del estado actual."""
        return str(self.estado)