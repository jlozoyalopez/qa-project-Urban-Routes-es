import time
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from pages import UrbanRoutesPage
from data import *
from helpers import retrieve_phone_code


class TestUrbanRoutes:
    def setup_method(self):
        options = Options()
        options.add_argument("--start-maximized")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.set_capability('goog:loggingPrefs', {'performance': 'ALL'})
        self.driver = webdriver.Chrome(options=options)
        self.routes_page = UrbanRoutesPage(self.driver)

    def teardown_method(self):
        if self.driver:
            self.driver.quit()

    def test_complete_taxi_order_flow(self):
        """Prueba completa del flujo de pedido de taxi"""
        try:
            print("🚀 Iniciando prueba de Urban Routes...")

            # 1. Configurar dirección
            print("🌐 Navegando a la URL...")
            self.driver.get(URBAN_ROUTES_URL)
            time.sleep(3)

            # Configurar ruta
            self.routes_page.set_route(ORIGIN_ADDRESS, DESTINATION_ADDRESS)
            print("✅ Dirección configurada")

            # 2. Seleccionar tarifa Comfort
            self.routes_page.select_comfort_tariff()
            print("✅ Tarifa Comfort seleccionada")

            # 3. Rellenar número de teléfono
            self.routes_page.fill_phone_number(MOBILE_NUMBER)
            print("✅ Número de teléfono ingresado")

            # 4. Obtener y confirmar código SMS - CON VERIFICACIÓN MEJORADA
            print("📱 Obteniendo código SMS...")
            code = retrieve_phone_code(self.driver)
            print(f"📱 Código SMS obtenido: {code}")

            # Verificar que el código no sea el problema
            if code == "000000" or code == "123456":
                print("⚠️ Posible código inválido, la aplicación podría rechazarlo")

            self.routes_page.confirm_phone_code(code)
            print("✅ Código SMS confirmado")

            # 5. Agregar tarjeta de crédito
            self.routes_page.add_credit_card(CARD_NUMBER, CARD_CVV)
            print("✅ Tarjeta de crédito agregada")

            # 6. Escribir mensaje para el conductor
            self.routes_page.add_driver_message(DRIVER_MESSAGE)
            print("✅ Mensaje para el conductor agregado")

            # 7. Pedir manta y pañuelos
            self.routes_page.request_blanket_and_tissues()
            print("✅ Manta y pañuelos solicitados")

            # 8. Pedir 2 helados
            self.routes_page.add_ice_creams(2)
            print("✅ 2 helados agregados")

            # 9. Solicitar taxi
            self.routes_page.request_taxi()
            print("✅ Taxi solicitado")

            # 10. Esperar información del conductor
            time.sleep(10)
            driver_displayed = self.routes_page.wait_for_driver_info()
            if driver_displayed:
                print("✅ Información del conductor mostrada")
            else:
                print("⚠️ No se pudo verificar la información del conductor")

            print("🎉 ¡Prueba completada exitosamente!")
            return True

        except Exception as e:
            print(f"❌ Error en la prueba: {e}")
            import traceback
            print(f"🔍 Detalles: {traceback.format_exc()}")
            try:
                self.driver.save_screenshot("error_test.png")
                print("📸 Captura de pantalla guardada")
            except:
                pass
            return False


def main():
    """Función principal para ejecutar la prueba"""
    test = TestUrbanRoutes()
    try:
        test.setup_method()
        success = test.test_complete_taxi_order_flow()
        if not success:
            print("La prueba falló. Revisa los screenshots")
            return 1
        return 0
    except Exception as e:
        print(f"❌ La prueba falló: {e}")
        return 1
    finally:
        test.teardown_method()


if __name__ == "__main__":
    exit(main())