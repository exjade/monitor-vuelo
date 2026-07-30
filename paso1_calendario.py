from core import BookingState

def ejecutar_paso_1(state: BookingState):
    """
    Módulo Paso 1: Calendario / Generación de URL
    
    Construye la URL dinámica usando los parámetros del BookingState,
    navega directamente a la sección de Vuelos (saltándose el formulario visual
    del calendario para mayor robustez) y registra el costo de la sección.
    """
    
    origin = state.metadata["origen"]
    destination = state.metadata["destino"]
    date_str = state.metadata["fecha_vuelo"]
    passengers = state.metadata["pasajeros"]
    
    # Construcción de la URL dinámica
    # Formato esperado de fecha: YYYYMMDD (ej. 20261020)
    target_url = f"https://www.vivaaerobus.com/es-mx/book/options?itineraryCode={origin}_{destination}_{date_str}&passengers=A{passengers}"
    
    print("[*] Obteniendo cookies de sesión desde la página principal...")
    state.page.goto("https://www.vivaaerobus.com/es-mx/", wait_until="commit", timeout=60000)
    state.page.wait_for_timeout(4000) # Esperamos unos segundos para que se asienten las cookies y Riskified
    
    print(f"[*] Paso 1 (Calendario): Navegando directamente a {target_url}")
    
    # wait_until="commit" hace que devuelva control apenas empieza a recibir el HTML,
    # sin esperar a que carguen todos los scripts/trackers que puedan colgarse (como FB events).
    state.page.goto(target_url, wait_until="commit", timeout=60000)
    
    # Esperamos explícitamente a que aparezca el contenedor de los resultados o precios
    try:
        state.page.wait_for_selector(".flight-option-results, .flight-option, .app-price", timeout=20000)
        print("[+] Contenido de vuelos cargado correctamente.")
    except Exception as e:
        print("[-] Advertencia: tardó mucho en cargar los vuelos o hay protección activa.")
    
    # En este paso, el costo es explícitamente $0
    state.set_cost("Calendario", 0.0)
    
    print("[+] Paso 1 completado. La página está lista para el Módulo 2 (Vuelos).\n")
    return state
