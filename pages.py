import time
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.keys import Keys
from locators import UrbanRoutesPageLocators as urpl


class UrbanRoutesPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 15)

    # 1. Configurar dirección
    def set_from(self, from_address):
        self.wait.until(EC.presence_of_element_located(urpl.from_field)).send_keys(from_address)

    def set_to(self, to_address):
        to_field = self.wait.until(EC.presence_of_element_located(urpl.to_field))
        to_field.send_keys(to_address)
        to_field.send_keys(Keys.ENTER)  # Presionar ENTER para confirmar
        time.sleep(2)

    def get_from(self):
        return self.driver.find_element(*urpl.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*urpl.to_field).get_property('value')

    def set_route(self, from_address, to_address):
        self.set_from(from_address)
        self.set_to(to_address)

    # 2. Seleccionar tarifa Comfort
    def get_request_taxi_button(self):
        return self.wait.until(EC.element_to_be_clickable(urpl.request_taxi_button))

    def click_request_taxi_button(self):
        self.get_request_taxi_button().click()
        time.sleep(2)

    def get_comfort_rate_icon(self):
        return self.wait.until(EC.element_to_be_clickable(urpl.comfort_rate))

    def click_comfort_rate_icon(self):
        self.get_comfort_rate_icon().click()
        time.sleep(1)

    def is_comfort_rate_selected(self):
        try:
            comfort_icon = self.get_comfort_rate_icon()
            return "active" in comfort_icon.get_attribute("class")
        except:
            return False

    # 3. Configurar número de teléfono
    def get_phone_number_button(self):
        return self.wait.until(EC.presence_of_element_located(urpl.phone_number_button))

    def click_phone_number_button(self):
        self.get_phone_number_button().click()
        time.sleep(1)

    def set_phone_number(self, phone):
        self.wait.until(EC.presence_of_element_located(urpl.phone_number_field)).send_keys(phone)

    def get_phone_number(self):
        return self.driver.find_element(*urpl.phone_number_field).get_property('value')

    def get_phone_form_next_button(self):
        return self.wait.until(EC.presence_of_element_located(urpl.phone_form_next_button))

    def click_phone_form_next_button(self):
        self.get_phone_form_next_button().click()
        time.sleep(3)

    def set_confirmation_code(self, code):
        self.wait.until(EC.presence_of_element_located(urpl.code_number)).send_keys(code)

    def get_confirm_code_button(self):
        return self.wait.until(EC.presence_of_element_located(urpl.confirm_code_button))

    def click_confirm_code_button(self):
        self.get_confirm_code_button().click()
        time.sleep(2)

    # 4. Configurar tarjeta de crédito
    def get_payment_method_button(self):
        return self.wait.until(EC.presence_of_element_located(urpl.payment_method_button))

    def click_payment_method_button(self):
        self.get_payment_method_button().click()
        time.sleep(2)

    def get_add_card_button(self):
        return self.wait.until(EC.presence_of_element_located(urpl.add_card_button))

    def click_add_card_button(self):
        self.get_add_card_button().click()
        time.sleep(2)

    def get_card_number_field(self):
        return self.wait.until(EC.presence_of_element_located(urpl.card_number_field))

    def set_card_number_field(self, card_number):
        self.get_card_number_field().send_keys(card_number)

    def get_card_code_field(self):
        return self.wait.until(EC.presence_of_element_located(urpl.card_code_field))

    def set_card_code_field(self, card_code):
        self.get_card_code_field().send_keys(card_code)

    def set_click_outside_to_activate(self):
        self.wait.until(EC.presence_of_element_located(urpl.click_out_to_activate_add_card_details_button)).click()
        time.sleep(1)

    def get_add_card_details_button(self):
        return self.wait.until(EC.presence_of_element_located(urpl.add_card_details_button))

    def click_add_card_details_button(self):
        self.get_add_card_details_button().click()
        time.sleep(2)

    def get_close_card_section_button(self):
        return self.wait.until(EC.presence_of_element_located(urpl.close_card_section_button))

    def click_close_card_section_button(self):
        self.get_close_card_section_button().click()
        time.sleep(1)

    def is_card_added(self):
        try:
            return self.wait.until(EC.presence_of_element_located(urpl.card_image)).is_displayed()
        except:
            return False

    # 5. Mensaje para el conductor
    def get_message_for_driver_field(self):
        return self.wait.until(EC.presence_of_element_located(urpl.message_for_driver_field))

    def set_message_for_driver_field(self, message_for_driver):
        self.get_message_for_driver_field().send_keys(message_for_driver)

    def get_message_for_driver(self):
        return self.driver.find_element(*urpl.message_for_driver_field).get_property('value')

    # 6. Manta y pañuelos
    def get_blanket_tissues_slider(self):
        return self.wait.until(EC.presence_of_element_located(urpl.blanket_tissues_slider))

    def click_blanket_tissues_slider(self):
        self.get_blanket_tissues_slider().click()
        time.sleep(1)

    def is_blanket_tissues_selected(self):
        try:
            checkbox = self.wait.until(EC.presence_of_element_located(urpl.blanket_tissues_checkbox))
            return checkbox.is_selected()
        except:
            return False

    # 7. Helados
    def get_ice_cream_counter_plus(self):
        return self.wait.until(EC.presence_of_element_located(urpl.ice_cream_counter_plus))

    def click_ice_cream_counter_plus(self):
        self.get_ice_cream_counter_plus().click()
        time.sleep(0.5)

    def get_ice_cream_count(self):
        try:
            ice_cream_number = self.wait.until(EC.presence_of_element_located(urpl.ice_cream_counter))
            return int(ice_cream_number.text)
        except:
            return 0

    # 8. Solicitar taxi
    def get_request_taxi_now_button(self):
        return self.wait.until(EC.presence_of_element_located(urpl.request_taxi_now_button))

    def click_request_taxi_now_button(self):
        self.get_request_taxi_now_button().click()
        time.sleep(5)

    def get_order_progress_details(self):
        return self.wait.until(EC.presence_of_element_located(urpl.order_progress_details))

    def is_order_progress_modal_active(self):
        try:
            return self.get_order_progress_details().is_displayed()
        except:
            return False