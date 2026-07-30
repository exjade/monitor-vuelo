import datetime
from playwright.sync_api import sync_playwright
from playwright_stealth import Stealth
from core import BookingState
from paso1_calendario import ejecutar_paso_1

def obtener_fechas_a_revisar(fecha_inicio: str, num_dias: int):
    """
    Genera una lista de fechas en formato YYYYMMDD empezando desde fecha_inicio.
    """
    fechas = []
    fecha_dt = datetime.datetime.strptime(fecha_inicio, "%Y%m%d")
    for i in range(num_dias):
        fecha_actual = fecha_dt + datetime.timedelta(days=i)
        fechas.append(fecha_actual.strftime("%Y%m%d"))
    return fechas

def main():
    origen = "CJS"
    destino = "CUN"
    fecha_deseada = "20261020"  # 20 de Octubre
    pasajeros = 1
    
    # Generamos la fecha del 20 de octubre + los siguientes 13 días (14 días en total)
    dias_a_revisar = obtener_fechas_a_revisar(fecha_deseada, 14)
    
    print("=== INICIANDO AUTOMATIZACIÓN MODULAR ===")
    print(f"Días a revisar: {len(dias_a_revisar)}")
    
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            args=["--disable-blink-features=AutomationControlled"]
        )
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            permissions=[] # Bloquea popups de geolocalización y notificaciones
        )
        
        # PRIMERA PARTE: El día deseado inicialmente (20 Octubre)
        print(f"\n---> Ejecutando fecha deseada: {fecha_deseada}")
        page = context.new_page()
        Stealth().apply_stealth_sync(page)
        state = BookingState(page, origen, destino, fecha_deseada, pasajeros)
        
        # Ejecutamos el módulo 1
        ejecutar_paso_1(state)
        
        # Mostramos el resumen parcial del state actual
        print(state.get_summary())
        
        page.close()
        
        # SEGUNDA PARTE: Iteración por los próximos días
        print("\n---> Iterando por los siguientes días...")
        
        for fecha in dias_a_revisar[1:]:  # Omitimos el primero porque ya lo hicimos
            print(f"\nEjecutando para fecha: {fecha}")
            page = context.new_page()
            Stealth().apply_stealth_sync(page)
            
            # Nuevo state para llevar contabilidad fresca de este vuelo
            state = BookingState(page, origen, destino, fecha, pasajeros)
            ejecutar_paso_1(state)
            
            print(state.get_summary())
            
            page.close()
            
        browser.close()

if __name__ == "__main__":
    main()
