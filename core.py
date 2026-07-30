import datetime

class BookingState:
    def __init__(self, page, origin, destination, date_str, passengers=1):
        """
        Inicializa el estado de la automatización para una ejecución particular.
        
        :param page: Instancia de Playwright (Page) activa.
        :param origin: Código de origen (ej. CJS).
        :param destination: Código de destino (ej. CUN).
        :param date_str: Fecha de vuelo en formato YYYYMMDD.
        :param passengers: Número de pasajeros.
        """
        self.page = page
        
        # Metadata de ejecución y búsqueda
        self.metadata = {
            "timestamp_ejecucion": datetime.datetime.now().isoformat(),
            "origen": origin,
            "destino": destination,
            "fecha_vuelo": date_str,
            "pasajeros": passengers
        }
        
        # Registro de costos por sección
        self.costs = {
            "Calendario": 0.0,
            "Vuelos": 0.0,
            "Combos": 0.0,
            "Pasajeros": 0.0,
            "Adicionales": 0.0,
            "Asientos": 0.0,
            "Hotel": 0.0,
            "Pagos": 0.0
        }
    
    def add_cost(self, step_name: str, cost: float):
        """Añade un costo a la sección especificada."""
        if step_name in self.costs:
            self.costs[step_name] += cost
        else:
            print(f"Advertencia: Paso {step_name} no reconocido.")
            
    def set_cost(self, step_name: str, cost: float):
        """Establece el costo de la sección especificada."""
        if step_name in self.costs:
            self.costs[step_name] = cost
        else:
            print(f"Advertencia: Paso {step_name} no reconocido.")
            
    def get_total_cost(self):
        """Calcula el costo total sumando todas las secciones."""
        return sum(self.costs.values())
        
    def get_summary(self):
        """Devuelve un string con el resumen detallado de costos y metadata."""
        summary = f"\n=== RESUMEN DE COMPRA ===\n"
        summary += f"Ejecutado el: {self.metadata['timestamp_ejecucion']}\n"
        summary += f"Ruta: {self.metadata['origen']} -> {self.metadata['destino']}\n"
        summary += f"Fecha de Vuelo: {self.metadata['fecha_vuelo']} | Pasajeros: {self.metadata['pasajeros']}\n"
        summary += "-" * 30 + "\n"
        
        for step, cost in self.costs.items():
            summary += f"{step:<12}: ${cost:.2f}\n"
            
        summary += "-" * 30 + "\n"
        summary += f"{'TOTAL FINAL':<12}: ${self.get_total_cost():.2f}\n"
        summary += "=" * 25 + "\n"
        return summary
