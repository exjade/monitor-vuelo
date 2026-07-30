# Monitor de Vuelos Vivaaerobus con GitHub Actions

Este repositorio contiene un bot automatizado que revisa periódicamente los precios de un vuelo en Vivaaerobus y te notifica por Telegram si el precio baja de un umbral específico. 

Al ejecutarse en GitHub Actions, es completamente **gratuito** (dentro del límite de 2000 minutos mensuales), utiliza una **IP dinámica** en cada ejecución, y crea una sesión de navegador **limpia sin cookies ni caché**, lo que evita sesgos de precios.

## Requisitos previos

1. Una cuenta de GitHub.
2. Una cuenta de Telegram.

## Paso 1: Configurar el bot de Telegram

1. En Telegram, busca a `@BotFather`.
2. Envíale el comando `/newbot` y sigue las instrucciones para ponerle nombre a tu bot.
3. `@BotFather` te dará un **Token de acceso** (HTTP API Token). Guárdalo.
4. Inicia un chat con tu nuevo bot buscando su nombre y dándole en "Start" (o enviando un mensaje como "hola").
5. Necesitas tu `chat_id`. Para obtenerlo, reenvía un mensaje tuyo a la cuenta `@userinfobot` o abre en tu navegador: `https://api.telegram.org/bot<TU_TOKEN>/getUpdates` (busca `"chat":{"id":123456789}`).

## Paso 2: Configurar este repositorio

1. Si no lo has hecho, sube estos archivos a un repositorio **Privado** en tu cuenta de GitHub.
2. Ve a la pestaña **Settings** > **Secrets and variables** > **Actions** de tu repositorio.
3. Haz clic en **New repository secret** y añade dos secretos:
   - Name: `TELEGRAM_TOKEN` | Secret: (El token de @BotFather)
   - Name: `TELEGRAM_CHAT_ID` | Secret: (Tu ID numérico)

## Paso 3: Personalizar el Scraper

Abre el archivo `scraper_vivaaerobus.py` y modifica las siguientes variables:

- `TARGET_URL`: Pon la URL exacta de tu búsqueda en Vivaaerobus.
- `PRICE_THRESHOLD`: El precio máximo (en pesos) al que quieres ser notificado (ej. `1500`).
- `PRICE_SELECTOR`: **MUY IMPORTANTE**. Este es el selector CSS que Playwright buscará para extraer el precio. Inspecciona la página web de Vivaaerobus (Click derecho > Inspeccionar) en el elemento del precio, y coloca el selector adecuado (ej. `span.price-total`).

## Paso 4: Ejecución

El workflow está configurado en `.github/workflows/monitor-vuelo.yml` para correr automáticamente cada 4 horas. 

También puedes ejecutarlo manualmente para probar:
1. Ve a la pestaña **Actions** en GitHub.
2. Selecciona **Monitor Vuelo Vivaaerobus** en la izquierda.
3. Haz clic en el botón **Run workflow**.

Si hay errores extrayendo el precio, revisa los logs de ejecución en Actions, y el archivo `error_screenshot.png` (si lo extrajiste como artefacto) para ver qué está bloqueando la extracción o si el selector CSS cambió.
# monitor-vuelo
