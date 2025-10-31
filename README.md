# Urban Routes - Automatización de Pruebas

## Descripción del Proyecto
Automatización completa del flujo de solicitud de taxi en Urban Routes implementando **9 pruebas independientes** con Selenium WebDriver y Page Object Model.

## Características Principales
- ✅ **9 pruebas unitarias independientes** con assertions específicos
- ✅ **Page Object Model** para código mantenible y reutilizable
- ✅ **Manejo robusto de elementos dinámicos** y overlays
- ✅ **Obtención automática de código SMS** desde logs del navegador
- ✅ **Setup optimizado** - navegador se abre una vez para todas las pruebas

## Estructura de Pruebas
1. `test_01_set_route` - Configuración de direcciones
2. `test_02_select_comfort_rate` - Selección de tarifa Comfort  
3. `test_03_set_phone_number` - Registro y verificación telefónica
4. `test_04_add_credit_card` - Configuración de método de pago
5. `test_05_write_message_for_driver` - Mensaje personalizado
6. `test_06_add_blanket_and_tissues` - Solicitud de comfort
7. `test_07_add_ice_cream` - Pedido de complementos
8. `test_08_request_taxi` - Confirmación de solicitud
9. `test_09_driver_info_displayed` - Verificación de conductor

## Ejecución de Pruebas
```bash
# Ejecutar todas las pruebas
pytest test_urban_routes.py -v

# Ejecutar prueba específica
pytest test_urban_routes.py::TestUrbanRoutes::test_01_set_route -v

qa-project-Urban-Routes-es/
├── test_urban_routes.py  # 9 pruebas independientes
├── pages.py              # Page Object Model
├── locators.py           # Localizadores
├── helpers.py            # Función para código SMS
├── data.py               # Configuración y URLs
└── README.md             # Documentación

