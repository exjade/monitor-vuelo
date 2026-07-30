import os
import sys
import datetime
import requests
from playwright.sync_api import sync_playwright

# === CONFIGURACIÓN ===
# URL de la búsqueda (Actualízala con tu ruta y fechas)
TARGET_URL = "https://www.vivaaerobus.com/es-mx/flight/CJS-CUN/2026-10-15?adults=1"

# Selector CSS del precio (Debes inspeccionar el sitio para obtener el selector actual)
# Ejemplo hipotético: ".price-display .amount"
PRICE_SELECTOR = "span.total-price" 

# Umbral de precio para notificar
PRICE_THRESHOLD = 1500

# Credenciales de Telegram (Se leen de los secretos de GitHub Actions)
TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")

def send_telegram_message(message):
    """Envía un mensaje a través de Telegram."""
    if not TELEGRAM_TOKEN or not TELEGRAM_CHAT_ID:
        print("Faltan credenciales de Telegram. No se enviará notificación.")
        return
        
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message,
        "parse_mode": "HTML"
    }
    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        print("Notificación enviada exitosamente.")
    except Exception as e:
        print(f"Error al enviar notificación: {e}")

def get_flight_price():
    """Navega a la página y extrae el precio del vuelo."""
    with sync_playwright() as p:
        # Iniciamos el navegador sin contexto previo (cache o cookies)
        browser = p.chromium.launch(headless=True)
        # Se puede configurar un user-agent específico para evitar bloqueos básicos
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = context.new_page()
        
        print(f"Navegando a: {TARGET_URL}")
        try:
            # Esperamos a que la red esté inactiva (la página cargó completamente)
            page.goto(TARGET_URL, wait_until="networkidle", timeout=60000)
            
            # Esperamos a que el elemento del precio aparezca
            page.wait_for_selector(PRICE_SELECTOR, timeout=30000)
            
            # Extraemos el texto del elemento
            price_text = page.locator(PRICE_SELECTOR).first.inner_text()
            print(f"Texto del precio encontrado: {price_text}")
            
            # Limpiamos el texto para convertirlo a número (ej. "$1,250.00" -> 1250.0)
            clean_price = price_text.replace('$', '').replace(',', '').strip()
            price_value = float(clean_price)
            
            browser.close()
            return price_value
            
        except Exception as e:
            print(f"Error durante el scraping: {e}")
            # Si quieres ver qué vio el navegador cuando falló, puedes guardar un screenshot
            page.screenshot(path="error_screenshot.png")
            browser.close()
            return None

def main():
    print(f"--- Ejecución iniciada: {datetime.datetime.now()} ---")
    price = get_flight_price()
    
    if price is None:
        print("No se pudo obtener el precio.")
        sys.exit(1)
        
    print(f"Precio actual: ${price:.2f}")
    
    # Guardar en un historial simple
    with open("historial.txt", "a") as f:
        f.write(f"{datetime.datetime.now().isoformat()},{price}\n")
        
    if price <= PRICE_THRESHOLD:
        message = (
            f"🚨 <b>¡Vuelo a buen precio!</b>\n\n"
            f"💰 Precio actual: ${price:.2f}\n"
            f"📉 Umbral: ${PRICE_THRESHOLD}\n\n"
            f"🔗 <a href='{TARGET_URL}'>Reservar aquí</a>"
        )
        send_telegram_message(message)
    else:
        print(f"El precio (${price}) aún es mayor al umbral (${PRICE_THRESHOLD}).")

if __name__ == "__main__":
    main()
