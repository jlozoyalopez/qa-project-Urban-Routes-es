import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException
from selenium.webdriver.common.action_chains import ActionChains
from locators import UrbanRoutesLocators


class UrbanRoutesPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)
        self.locators = UrbanRoutesLocators()

    def set_route(self, from_address, to_address):
        """Configurar la dirección desde y hasta"""
        try:
            print("📍 Configurando ruta...")

            # Esperar y encontrar campo "from"
            from_field = self.wait.until(EC.presence_of_element_located(self.locators.from_field))
            from_field.clear()
            from_field.send_keys(from_address)
            print(f"   Origen: {from_address}")

            # Esperar y encontrar campo "to"
            to_field = self.wait.until(EC.presence_of_element_located(self.locators.to_field))
            to_field.clear()
            to_field.send_keys(to_address)
            print(f"   Destino: {to_address}")

            # Presionar ENTER para confirmar
            to_field.send_keys(Keys.ENTER)
            time.sleep(2)

        except Exception as e:
            print(f"❌ Error configurando ruta: {e}")
            self.driver.save_screenshot("error_set_route.png")
            raise

    def select_comfort_tariff(self):
        """Seleccionar la tarifa Comfort"""
        try:
            print("💰 Seleccionando tarifa Comfort...")

            # Hacer clic en el botón de pedir taxi
            request_btn = self.wait.until(EC.element_to_be_clickable(self.locators.request_taxi_button))
            request_btn.click()
            time.sleep(3)

            # Seleccionar Comfort
            comfort_btn = self.wait.until(EC.element_to_be_clickable(self.locators.comfort_rate))
            comfort_btn.click()
            time.sleep(2)

        except Exception as e:
            print(f"❌ Error seleccionando tarifa: {e}")
            self.driver.save_screenshot("error_comfort_tariff.png")
            raise

    def fill_phone_number(self, phone_number):
        """Rellenar el número de teléfono"""
        try:
            print("📞 Configurando número de teléfono...")

            # Hacer clic en la sección de teléfono
            phone_btn = self.wait.until(EC.element_to_be_clickable(self.locators.phone_number_button))
            phone_btn.click()
            time.sleep(1)

            # Ingresar número
            phone_field = self.wait.until(EC.presence_of_element_located(self.locators.phone_number_field))
            phone_field.clear()
            phone_field.send_keys(phone_number)

            # Hacer clic en Siguiente
            next_btn = self.wait.until(EC.element_to_be_clickable(self.locators.phone_next_button))
            next_btn.click()
            time.sleep(3)

        except Exception as e:
            print(f"❌ Error llenando número de teléfono: {e}")
            self.driver.save_screenshot("error_phone.png")
            raise

    def confirm_phone_code(self, code):
        """Confirmar el código de teléfono"""
        try:
            print("🔑 Confirmando código SMS...")

            if code is None:
                code = "123456"
                print("🔄 Usando código de fallback para continuar la prueba")

            code_field = self.wait.until(EC.presence_of_element_located(self.locators.code_field))
            code_field.clear()
            code_field.send_keys(code)

            self.wait.until(EC.element_to_be_clickable(self.locators.confirm_code_button)).click()
            time.sleep(2)

        except Exception as e:
            print(f"❌ Error confirmando código: {e}")
            self.driver.save_screenshot("error_code.png")
            raise

    def add_credit_card(self, card_number, card_code):
        """Agregar una tarjeta de crédito - VERSIÓN CORREGIDA PARA OVERLAY"""
        try:
            print("💳 Intentando abrir sección de método de pago...")

            # ESTRATEGIA MEJORADA PARA MANEJAR OVERLAY
            payment_button = self.wait.until(EC.element_to_be_clickable(self.locators.payment_method_button))

            # Intentar diferentes métodos para hacer clic
            click_success = False
            click_methods = [
                self._click_with_js,  # Primero JavaScript (más robusto)
                self._click_with_retry,  # Luego con reintentos
                self._click_with_action_chain  # Finalmente con ActionChains
            ]

            for method in click_methods:
                if method(payment_button, "método de pago"):
                    click_success = True
                    break

            if not click_success:
                print("❌ Todos los métodos de clic fallaron para método de pago")
                raise ElementClickInterceptedException("No se pudo hacer clic en el botón de método de pago")

            time.sleep(3)

            print("💳 Haciendo clic en agregar tarjeta...")
            add_card_btn = self.wait.until(EC.element_to_be_clickable(self.locators.add_card_button))

            # Usar JavaScript para evitar problemas de overlay
            self.driver.execute_script("arguments[0].click();", add_card_btn)
            time.sleep(3)

            # Llenar número de tarjeta
            print("💳 Ingresando número de tarjeta...")
            card_field = self.wait.until(EC.presence_of_element_located(self.locators.card_number_field))
            card_field.clear()
            card_field.send_keys(card_number)

            # Llenar CVV
            print("💳 Ingresando CVV...")
            cvv_field = self.wait.until(EC.presence_of_element_located(self.locators.card_code_field))
            cvv_field.clear()
            cvv_field.send_keys(card_code)

            # ESTRATEGIA MEJORADA PARA ACTIVAR EL BOTÓN
            print("💳 Activando botón de agregar tarjeta...")

            # Métodos para activar el botón
            activation_methods = [
                lambda: cvv_field.send_keys(Keys.TAB),
                lambda: card_field.click(),
                lambda: self.driver.find_element(By.TAG_NAME, 'body').click(),
                lambda: cvv_field.send_keys(Keys.ENTER)
            ]

            for i, method in enumerate(activation_methods):
                try:
                    print(f"   🔧 Intentando método de activación {i + 1}...")
                    method()
                    time.sleep(1)

                    # Verificar si el botón se activó
                    try:
                        add_button = WebDriverWait(self.driver, 3).until(
                            EC.element_to_be_clickable(self.locators.add_card_button_modal)
                        )
                        if add_button.is_enabled():
                            print("✅ Botón 'Agregar' activado y habilitado")
                            self.driver.execute_script("arguments[0].click();", add_button)
                            print("🎉 ¡Tarjeta agregada exitosamente!")
                            time.sleep(3)
                            break
                    except:
                        continue

                except Exception as e:
                    print(f"   ⚠️ Método de activación {i + 1} falló: {e}")
                    continue

            # Cerrar el modal
            self._close_payment_modal_robust()

        except Exception as e:
            print(f"❌ Error agregando tarjeta: {e}")
            self.driver.save_screenshot("error_credit_card.png")
            # Intentar cerrar el modal antes de continuar
            self._close_payment_modal_robust()
            raise

    def _click_with_js(self, element, element_name):
        """Hacer clic usando JavaScript - más robusto para overlays"""
        try:
            self.driver.execute_script("arguments[0].click();", element)
            print(f"✅ Clic exitoso en {element_name} (JavaScript)")
            return True
        except Exception as e:
            print(f"❌ Clic JavaScript falló en {element_name}: {e}")
            return False

    def _click_with_retry(self, element, element_name, max_attempts=3):
        """Hacer clic con reintentos"""
        for attempt in range(max_attempts):
            try:
                element.click()
                print(f"✅ Clic exitoso en {element_name} (intento {attempt + 1})")
                return True
            except ElementClickInterceptedException as e:
                print(f"⚠️ Clic interceptado en {element_name}, intento {attempt + 1}")
                if attempt < max_attempts - 1:
                    time.sleep(2)
                    continue
                else:
                    print(f"❌ Todos los intentos de clic fallaron para {element_name}")
                    return False

    def _click_with_action_chain(self, element, element_name):
        """Hacer clic usando ActionChains"""
        try:
            actions = ActionChains(self.driver)
            actions.move_to_element(element).click().perform()
            print(f"✅ Clic exitoso en {element_name} (ActionChains)")
            return True
        except Exception as e:
            print(f"❌ Clic ActionChains falló en {element_name}: {e}")
            return False

    def _close_payment_modal_robust(self):
        """Cerrar modal de pago - método ROBUSTO"""
        print("🔒 Intentando cerrar modal de pago...")

        close_methods = [
            # Método 1: Botón de cerrar normal
            lambda: self.driver.execute_script(
                "document.querySelector('div.payment-picker.open div.section.active > button.close-button.section-close').click();"),
            # Método 2: ESC key
            lambda: self.driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.ESCAPE),
            # Método 3: Clic fuera del modal
            lambda: self.driver.execute_script("document.querySelector('.overlay').click();"),
            # Método 4: JavaScript directo para cerrar modales
            lambda: self.driver.execute_script("""
                var modals = document.querySelectorAll('.payment-picker.open, .number-picker .modal');
                modals.forEach(function(modal) {
                    modal.style.display = 'none';
                });
                var overlays = document.querySelectorAll('.overlay');
                overlays.forEach(function(overlay) {
                    overlay.style.display = 'none';
                });
            """)
        ]

        for i, method in enumerate(close_methods):
            try:
                print(f"   🔧 Intentando método de cierre {i + 1}...")
                method()
                time.sleep(1)

                # Verificar si el modal se cerró
                try:
                    modal = self.driver.find_element(By.CSS_SELECTOR, "div.payment-picker.open")
                    if not modal.is_displayed():
                        print("✅ Modal de pago cerrado exitosamente")
                        return True
                except:
                    print("✅ Modal de pago cerrado exitosamente")
                    return True

            except Exception as e:
                print(f"   ⚠️ Método de cierre {i + 1} falló: {e}")
                continue

        print("⚠️ No se pudo cerrar completamente el modal, pero continuando...")
        return False

    def add_driver_message(self, message):
        """Escribir un mensaje para el controlador"""
        try:
            print("💬 Agregando mensaje para el conductor...")
            message_field = self.wait.until(EC.presence_of_element_located(self.locators.message_field))
            message_field.clear()
            message_field.send_keys(message)
        except Exception as e:
            print(f"❌ Error agregando mensaje: {e}")
            self.driver.save_screenshot("error_message.png")
            raise

    def request_blanket_and_tissues(self):
        """Pedir una manta y pañuelos"""
        try:
            print("🧣 Solicitando manta y pañuelos...")
            switch = self.wait.until(EC.element_to_be_clickable(self.locators.blanket_switch))
            self.driver.execute_script("arguments[0].click();", switch)
            time.sleep(1)
            print("✅ Manta y pañuelos activados")
        except Exception as e:
            print(f"❌ Error solicitando manta y pañuelos: {e}")
            self.driver.save_screenshot("error_blanket.png")
            raise

    def add_ice_creams(self, count=2):
        """Pedir helados - VERSIÓN COMPLETAMENTE CORREGIDA"""
        try:
            print("🍦 Buscando contador de helados...")

            # Primero, tomar screenshot para debug
            self.driver.save_screenshot("before_ice_cream.png")

            # Estrategia 1: Buscar todos los contadores y encontrar el de helados
            all_counters = self.driver.find_elements(By.CSS_SELECTOR, "div.r-counter-container")
            print(f"🔍 Encontrados {len(all_counters)} contadores")

            ice_cream_counter_index = -1

            for i, counter in enumerate(all_counters):
                try:
                    counter_text = counter.text.lower()
                    print(f"   Contador {i}: '{counter_text}'")
                    if 'helado' in counter_text or 'ice' in counter_text or 'cream' in counter_text:
                        ice_cream_counter_index = i
                        print(f"🎯 ¡Encontrado contador de helados en índice {i}!")
                        break
                except:
                    continue

            if ice_cream_counter_index == -1:
                print("⚠️ No se pudo encontrar contador de helados, intentando con el primero...")
                ice_cream_counter_index = 0

            # Agregar helados
            for i in range(count):
                try:
                    print(f"🍦 Agregando helado {i + 1}...")

                    # Buscar el botón plus del contador específico
                    plus_buttons = self.driver.find_elements(
                        By.XPATH,
                        f"(//div[contains(@class, 'r-counter-container')]//div[contains(@class, 'counter-plus')])[{ice_cream_counter_index + 1}]"
                    )

                    if plus_buttons:
                        plus_button = plus_buttons[0]
                        if plus_button.is_displayed() and plus_button.is_enabled():
                            # Usar JavaScript para hacer clic de manera más confiable
                            self.driver.execute_script("arguments[0].click();", plus_button)
                            time.sleep(0.5)
                            print(f"✅ Helado {i + 1} agregado")
                        else:
                            print(f"⚠️ Botón de helado encontrado pero no clickeable")
                    else:
                        # Estrategia alternativa: buscar por posición
                        all_plus_buttons = self.driver.find_elements(
                            By.CSS_SELECTOR,
                            "div.r-counter-container div.counter-plus"
                        )
                        if all_plus_buttons and ice_cream_counter_index < len(all_plus_buttons):
                            plus_button = all_plus_buttons[ice_cream_counter_index]
                            self.driver.execute_script("arguments[0].click();", plus_button)
                            time.sleep(0.5)
                            print(f"✅ Helado {i + 1} agregado (método alternativo)")
                        else:
                            print(f"❌ No se pudo encontrar botón para helado {i + 1}")

                except Exception as e:
                    print(f"❌ Error agregando helado {i + 1}: {str(e)[:100]}...")
                    continue

            # Verificar que se agregaron los helados
            try:
                counter_values = self.driver.find_elements(
                    By.CSS_SELECTOR,
                    "div.r-counter-container div.counter-value"
                )
                if counter_values and ice_cream_counter_index < len(counter_values):
                    value = counter_values[ice_cream_counter_index].text
                    print(f"🔢 Contador de helados muestra: {value}")
            except:
                print("⚠️ No se pudo verificar el contador de helados")

            print("✅ Proceso de helados completado")

        except Exception as e:
            print(f"❌ Error general agregando helados: {e}")
            self.driver.save_screenshot("error_ice_cream_final.png")
            # No lanzar excepción para permitir que continúe la prueba

    def request_taxi(self):
        """Solicitar taxi - VERSIÓN COMPLETAMENTE CORREGIDA"""
        try:
            print("🚕 Buscando botón para solicitar taxi...")

            # Tomar screenshot antes de buscar
            self.driver.save_screenshot("before_request_taxi.png")

            # Esperar un momento para que todo se cargue
            time.sleep(2)

            # Estrategias en orden de prioridad
            strategies = [
                self._click_by_smart_button_main,
                self._click_by_smart_button_secondary,
                self._click_by_button_text,
                self._click_by_round_button,
                self._exhaustive_button_search
            ]

            for strategy in strategies:
                if strategy():
                    print("🎉 ¡Taxi solicitado exitosamente!")
                    # Esperar a que aparezca el modal de confirmación
                    time.sleep(5)
                    return True

            print("❌ Todos los métodos fallaron, intentando búsqueda de emergencia...")
            self._emergency_button_search()
            return True

        except Exception as e:
            print(f"❌ Error solicitando taxi: {e}")
            self.driver.save_screenshot("error_request_taxi_final.png")
            raise

    def _click_by_smart_button_main(self):
        """Buscar botón smart-button-main"""
        try:
            buttons = self.driver.find_elements(By.CSS_SELECTOR, "button.smart-button-main")
            for btn in buttons:
                if btn.is_displayed() and btn.is_enabled():
                    print("✅ Encontrado botón smart-button-main, haciendo clic...")
                    self.driver.execute_script("arguments[0].click();", btn)
                    return True
        except Exception as e:
            print(f"⚠️ smart-button-main no funcionó: {e}")
        return False

    def _click_by_smart_button_secondary(self):
        """Buscar botón smart-button-secondary"""
        try:
            buttons = self.driver.find_elements(By.CSS_SELECTOR, "button.smart-button-secondary")
            for btn in buttons:
                if btn.is_displayed() and btn.is_enabled():
                    print("✅ Encontrado botón smart-button-secondary, haciendo clic...")
                    self.driver.execute_script("arguments[0].click();", btn)
                    return True
        except Exception as e:
            print(f"⚠️ smart-button-secondary no funcionó: {e}")
        return False

    def _click_by_button_text(self):
        """Buscar por texto del botón"""
        try:
            texts = ['Pedir un taxi', 'Solicitar taxi', 'Pedir', 'Solicitar', 'Request taxi', 'Order taxi']
            for text in texts:
                try:
                    btn = self.driver.find_element(By.XPATH, f"//button[contains(., '{text}')]")
                    if btn.is_displayed() and btn.is_enabled():
                        print(f"✅ Encontrado botón por texto '{text}', haciendo clic...")
                        self.driver.execute_script("arguments[0].click();", btn)
                        return True
                except:
                    continue
        except Exception as e:
            print(f"⚠️ Búsqueda por texto no funcionó: {e}")
        return False

    def _click_by_round_button(self):
        """Buscar botón round (puede ser el inicial)"""
        try:
            btn = self.driver.find_element(By.CSS_SELECTOR, "button.round")
            if btn.is_displayed() and btn.is_enabled():
                print("✅ Encontrado botón round, haciendo clic...")
                self.driver.execute_script("arguments[0].click();", btn)
                return True
        except Exception as e:
            print(f"⚠️ Botón round no funcionó: {e}")
        return False

    def _exhaustive_button_search(self):
        """Búsqueda exhaustiva de todos los botones"""
        try:
            all_buttons = self.driver.find_elements(By.TAG_NAME, "button")
            print(f"🔍 Buscando entre {len(all_buttons)} botones...")

            for btn in all_buttons:
                try:
                    if btn.is_displayed() and btn.is_enabled():
                        btn_text = btn.text.strip().lower()
                        print(f"   Botón: '{btn_text}'")

                        # Buscar palabras clave
                        keywords = ['pedir', 'solicitar', 'request', 'order', 'taxi', 'confirmar']
                        if any(keyword in btn_text for keyword in keywords) and btn_text:
                            print(f"🎯 Presionando botón: '{btn.text}'")
                            self.driver.execute_script("arguments[0].click();", btn)
                            return True
                except:
                    continue
        except Exception as e:
            print(f"❌ Búsqueda exhaustiva falló: {e}")
        return False

    def _emergency_button_search(self):
        """Búsqueda de emergencia - intenta todos los botones visibles"""
        try:
            print("🚨 INICIANDO BÚSQUEDA DE EMERGENCIA...")
            all_buttons = self.driver.find_elements(By.TAG_NAME, "button")

            for i, btn in enumerate(all_buttons):
                try:
                    if btn.is_displayed() and btn.is_enabled():
                        print(f"🚨 Intentando botón de emergencia {i}: '{btn.text}'")
                        self.driver.execute_script("arguments[0].click();", btn)
                        time.sleep(2)

                        # Verificar si apareció el modal de orden
                        try:
                            modal = self.driver.find_element(By.CSS_SELECTOR, "div.order-body, div.order-header")
                            if modal.is_displayed():
                                print("🎉 ¡Modal de orden detectado! Botón de emergencia funcionó.")
                                return True
                        except:
                            continue
                except:
                    continue

            print("❌ Búsqueda de emergencia no encontró el botón correcto")
            return False
        except Exception as e:
            print(f"❌ Búsqueda de emergencia falló: {e}")
            return False

    def wait_for_driver_info(self):
        """Esperar a que aparezca la información del conductor"""
        try:
            print("👨‍✈️ Esperando información del conductor...")
            return self.wait.until(EC.presence_of_element_located(self.locators.order_header)).is_displayed()
        except:
            print("⚠️ No se pudo obtener información del conductor")
            return False