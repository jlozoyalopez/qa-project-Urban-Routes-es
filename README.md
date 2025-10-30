# Urban Routes - Automatización de Pruebas

## Descripción del Proyecto
Este proyecto automatiza el flujo completo de solicitud de un taxi en la aplicación Urban Routes utilizando Selenium WebDriver con Python. Las pruebas cubren todo el proceso desde la configuración de la ruta hasta la confirmación del conductor asignado, implementando el patrón Page Object Model para un código mantenible y escalable.

## Tecnologías y Técnicas Utilizadas

### Tecnologías
- **Python 3.x** - Lenguaje de programación principal
- **Selenium WebDriver** - Framework de automatización web
- **ChromeDriver** - Controlador para navegador Chrome
- **Pytest** - Framework de testing para ejecución de pruebas

### Técnicas y Patrones
- **Page Object Model (POM)** - Patrón de diseño para organizar selectores y métodos
- **WebDriverWait** - Esperas explícitas para manejar elementos dinámicos
- **Manejo de overlays y modales** - Estrategias robustas para interacciones complejas
- **Captura de screenshots** - Para debugging y documentación de errores
- **Manejo de logs del navegador** - Para interceptar y obtener códigos SMS automáticamente
- **Múltiples estrategias de localización** - ID, CSS Selectors, XPath, Class Name

## Funcionalidades Probadas

### Flujo Completo de Solicitud de Taxi
1. **Configuración de ruta** - Establecer direcciones de origen y destino
2. **Selección de tarifa** - Elegir la tarifa Comfort específicamente
3. **Verificación de teléfono** - Ingresar número y confirmar código SMS automáticamente
4. **Método de pago** - Agregar tarjeta de crédito con validación de CVV
5. **Preferencias del viaje**:
   - Mensaje personalizado para el conductor
   - Solicitud de manta y pañuelos
   - Pedido de 2 helados
6. **Solicitud final** - Confirmar el pedido y verificar la asignación del conductor

## Estructura del Proyecto

qa-project-Urban-Routes-es/
├── main.py          # Casos de prueba
├── pages.py         # Page Object Model
├── locators.py      # Localizadores
├── helpers.py       # Funciones auxiliares
├── data.py          # Configuración
├── README.md        # Documentación
└── requirements.txt # Dependencias


## Instrucciones de Ejecución

### Prerrequisitos
- Python 3.7 o superior
- Chrome browser instalado
- ChromeDriver compatible con tu versión de Chrome
- Conexión a internet para acceder al servidor de Urban Routes

### Instalación y Configuración
```bash
# Clonar el repositorio
git clone https://github.com/tu-usuario/qa-project-Urban-Routes-es.git
cd qa-project-Urban-Routes-es

# Instalar dependencias
pip install selenium pytest

# Ejecutar prueba completa
python main.py

# Ejecutar con pytest
pytest main.py -v

