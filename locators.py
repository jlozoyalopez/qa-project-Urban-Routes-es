from selenium.webdriver.common.by import By


class UrbanRoutesLocators:
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')
    request_taxi_button = (By.CSS_SELECTOR, 'button.round')
    comfort_rate = (By.XPATH, "//div[@class='tcard-title' and text()='Comfort']/..")
    phone_number_button = (By.CSS_SELECTOR, ".np-button")
    phone_number_field = (By.ID, "phone")
    phone_next_button = (By.CSS_SELECTOR, '.button.full')
    code_field = (By.ID, 'code')
    confirm_code_button = (By.CSS_SELECTOR, "div.section.active form div.buttons > button.button.full[type='submit']")
    payment_method_button = (By.CSS_SELECTOR, "div.pp-button.filled")
    add_card_button = (By.CSS_SELECTOR, "div.pp-row.disabled")
    card_number_field = (By.ID, "number")
    card_code_field = (By.CSS_SELECTOR, "input.card-input#code")
    click_out_to_activate = (By.CSS_SELECTOR, ".plc")
    add_card_button_modal = (By.XPATH, "//button[text()='Agregar' and not(@disabled)]")
    link_card_button = (By.XPATH, "//button[contains(text(), 'Enlace')]")
    close_payment_modal = (By.CSS_SELECTOR,
                           "div.payment-picker.open div.section.active > button.close-button.section-close")
    message_field = (By.ID, "comment")
    blanket_switch = (By.CSS_SELECTOR, "div.r-sw-container div.r-sw div.switch > span.slider.round")

    # LOCALIZADORES CORREGIDOS PARA HELADOS
    ice_cream_plus = (By.XPATH, "//div[contains(@class, 'r-counter-container')]//div[contains(@class, 'counter-plus')]")
    ice_cream_counter = (By.XPATH,
                         "//div[contains(@class, 'r-counter-container')]//div[contains(@class, 'counter-value')]")

    # LOCALIZADORES MEJORADOS PARA PEDIR TAXI
    request_taxi_final = (By.CSS_SELECTOR, "button.smart-button-main")
    request_taxi_secondary = (By.CSS_SELECTOR, "button.smart-button-secondary")
    request_taxi_by_text = (By.XPATH, "//button[contains(text(), 'Pedir un taxi') or contains(text(), 'Solicitar')]")

    # Nuevos localizadores para verificaciones
    payment_method_text = (By.CSS_SELECTOR, "div.pp-button.filled .pp-value-text")
    order_header = (By.CSS_SELECTOR, "div.order-header")
    order_body = (By.CSS_SELECTOR, "div.order-body")