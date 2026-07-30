Lo simplificaste mucho, lo que quiero es un scrapper de pricing en una ruta pero más que eso es una automatización 

Es importante tener un contador de cada sección del proceso de compra para llevar nuestro proceso interno de costes y al final hacer el ajuste ejemplo, los asientos para no complicarnos los añadiremos al contador en lugar de obligar que en la automatización se haga estrictamente la selección que es complicado 

asi me presentar un detalle a desglose total de cada paso y el precio final que dio la ruta en la página de pagos + tua

1. Calendario  $0
2. Vuelos $0
3. Combos $0
4. Pasajeros $0
5. Adicionales $0
6. Asientos $0
7. Hotel $0
8. Pagos $0



Acedemos a https://www.vivaaerobus.com/es-mx/


1. Cerrar un modal

<viva-icon-button _ngcontent-ng-c2377306455="" btnstyle="secondary" size="small" class="ng-star-inserted"><button type="" class="vba-icon-btn secondary small"><i _ngcontent-ng-c2377306455="" class="far fa-times"></i><!----></button></viva-icon-button>


El problema fuerte es que vivaaerobus maneja un stepper de 8 pasos, así que debemos modularizar cada paso

1. Calendario 
2. Vuelos
3. Combos
4. Pasajeros
5. Adicionales
6. Asientos
7. Hotel
8. Pagos


### Dinámico



Te incluiré imagenes de cada uno en la carpeta de cada paso Y:\Code\Antigravity\scrappe_flights\step_images






Y en la de docs cada documento de automatizacion con las estructuras html de la página

Y:\Code\Antigravity\scrappe_flights\docs


Y:\Code\Antigravity\scrappe_flights\docs\1_Calendario.md
Y:\Code\Antigravity\scrappe_flights\docs\2_Vuelos.md
Y:\Code\Antigravity\scrappe_flights\docs\3_Combos.md
Y:\Code\Antigravity\scrappe_flights\docs\4_Pasajeros.md
Y:\Code\Antigravity\scrappe_flights\docs\5_Adicionales.md
Y:\Code\Antigravity\scrappe_flights\docs\6_Asientos.md
Y:\Code\Antigravity\scrappe_flights\docs\7_Hotel.md
Y:\Code\Antigravity\scrappe_flights\docs\8_Pagos.md
