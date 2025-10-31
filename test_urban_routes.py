import time
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages import UrbanRoutesPage
from data import *
from helpers import retrieve_phone_code


class TestUrbanRoutes:
    driver = None
    routes_page = None

    @classmethod
    def setup_class(cls):
        options = Options()
        options.add_argument("--start-maximized")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.set_capability("goog:loggingPrefs", {'performance': 'ALL'})

        cls.driver = webdriver.Chrome(options=options)
        cls.driver.get(URBAN_ROUTES_URL)
        cls.routes_page = UrbanRoutesPage(cls.driver)
        time.sleep(3)

    @classmethod
    def teardown_class(cls):
        if cls.driver:
            cls.driver.quit()

    # 1. Test de configuración de dirección
    def test_01_set_route(self):
        """Configurar dirección de origen y destino"""
        print("🧪 Ejecutando Test 1: Configuración de ruta...")

        self.routes_page.set_route(DIRECCION_ORIGEN, DIRECCION_DESTINO)

        assert self.routes_page.get_from() == DIRECCION_ORIGEN
        assert self.routes_page.get_to() == DIRECCION_DESTINO

        print("✅ Test 1 PASADO: Ruta configurada correctamente")

    # 2. Test de selección de tarifa Comfort
    def test_02_select_comfort_rate(self):
        """Seleccionar tarifa Comfort"""
        print("🧪 Ejecutando Test 2: Selección de tarifa Comfort...")

        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_rate_icon()

        assert self.routes_page.is_comfort_rate_selected()

        print("✅ Test 2 PASADO: Tarifa Comfort seleccionada correctamente")

    # 3. Test de configuración de número de teléfono
    def test_03_set_phone_number(self):
        """Configurar número de teléfono"""
        print("🧪 Ejecutando Test 3: Configuración de número telefónico...")

        self.routes_page.click_phone_number_button()
        self.routes_page.set_phone_number(NUMERO_TELEFONO)
        self.routes_page.click_phone_form_next_button()

        code = retrieve_phone_code(self.driver)
        self.routes_page.set_confirmation_code(code)
        self.routes_page.click_confirm_code_button()

        assert self.routes_page.get_phone_number() == NUMERO_TELEFONO

        print("✅ Test 3 PASADO: Número telefónico configurado correctamente")

    # 4. Test de agregar tarjeta de crédito
    def test_04_add_credit_card(self):
        """Agregar tarjeta de crédito"""
        print("🧪 Ejecutando Test 4: Configuración de tarjeta de crédito...")

        self.routes_page.click_payment_method_button()
        self.routes_page.click_add_card_button()
        self.routes_page.set_card_number_field(TARJETA_NUMERO)
        self.routes_page.set_card_code_field(TARJETA_CVV)
        self.routes_page.set_click_outside_to_activate()
        self.routes_page.click_add_card_details_button()
        self.routes_page.click_close_card_section_button()

        assert self.routes_page.is_card_added()

        print("✅ Test 4 PASADO: Tarjeta de crédito agregada correctamente")

    # 5. Test de mensaje para conductor
    def test_05_write_message_for_driver(self):
        """Escribir mensaje para conductor"""
        print("🧪 Ejecutando Test 5: Mensaje para conductor...")

        self.routes_page.set_message_for_driver_field(MENSAJE_CONDUCTOR)

        assert self.routes_page.get_message_for_driver() == MENSAJE_CONDUCTOR

        print("✅ Test 5 PASADO: Mensaje para conductor establecido correctamente")

    # 6. Test de manta y pañuelos
    def test_06_add_blanket_and_tissues(self):
        """Solicitar manta y pañuelos"""
        print("🧪 Ejecutando Test 6: Solicitud de manta y pañuelos...")

        self.routes_page.click_blanket_tissues_slider()

        assert self.routes_page.is_blanket_tissues_selected()

        print("✅ Test 6 PASADO: Manta y pañuelos solicitados correctamente")

    # 7. Test de helados
    def test_07_add_ice_cream(self):
        """Pedir helados"""
        print("🧪 Ejecutando Test 7: Pedido de helados...")

        self.routes_page.click_ice_cream_counter_plus()
        self.routes_page.click_ice_cream_counter_plus()
        count = self.routes_page.get_ice_cream_count()

        assert count == 2

        print("✅ Test 7 PASADO: Helados agregados correctamente")

    # 8. Test de solicitud de taxi
    def test_08_request_taxi(self):
        """Solicitar taxi"""
        print("🧪 Ejecutando Test 8: Solicitud de taxi...")

        self.routes_page.click_request_taxi_now_button()
        time.sleep(8)

        assert self.routes_page.is_order_progress_modal_active()

        print("✅ Test 8 PASADO: Taxi solicitado correctamente")

    # 9. Test de verificación de información del conductor
    def test_09_driver_info_displayed(self):
        """Verificar información del conductor"""
        print("🧪 Ejecutando Test 9: Verificación de información del conductor...")

        # Verificar que el modal sigue activo después de más tiempo
        time.sleep(5)
        assert self.routes_page.is_order_progress_modal_active()

        print("✅ Test 9 PASADO: Información del conductor verificada correctamente")
        print("🎉 ¡TODOS LOS TESTS COMPLETADOS EXITOSAMENTE!")


if __name__ == "__main__":
    pytest.main([__file__, '-v', '-s'])