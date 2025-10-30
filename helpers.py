import time
import json
import re


def retrieve_phone_code(driver) -> str:
    """Función MEJORADA para obtener el código SMS correcto"""
    print("📞 Iniciando búsqueda MEJORADA de código SMS...")

    # Código de fallback
    FALLBACK_CODE = "123456"
    MAX_ATTEMPTS = 10

    try:
        # Esperar a que se procese la solicitud SMS
        print("⏳ Esperando a que se envíe el SMS...")
        time.sleep(5)

        for attempt in range(MAX_ATTEMPTS):
            try:
                print(f"🔍 Intento {attempt + 1}/{MAX_ATTEMPTS} - Buscando código SMS...")

                # Obtener logs de performance
                logs = driver.get_log('performance')
                print(f"   📊 Analizando {len(logs)} logs...")

                # Buscar en los logs más recientes primero
                for log in reversed(logs):
                    try:
                        log_data = json.loads(log['message'])
                        message = log_data.get('message', {})

                        # Buscar respuestas de red que contengan el código
                        if message.get('method') == 'Network.responseReceived':
                            params = message.get('params', {})
                            response = params.get('response', {})
                            url = response.get('url', '')

                            # Filtrar por URLs de API de SMS/number
                            if 'number' in url.lower() or 'sms' in url.lower() or 'code' in url.lower():
                                print(f"   📨 URL relevante encontrada: {url}")

                                request_id = params.get('requestId')
                                if request_id:
                                    try:
                                        # Obtener el cuerpo de la respuesta
                                        response_body = driver.execute_cdp_cmd('Network.getResponseBody', {
                                            'requestId': request_id
                                        })

                                        body = response_body.get('body', '')
                                        print(f"   📄 Body de respuesta: {body}")

                                        # Buscar código de diferentes formas
                                        codes_found = []

                                        # Patrón 1: Buscar números de 4-6 dígitos
                                        digit_pattern = r'\b\d{4,6}\b'
                                        digit_matches = re.findall(digit_pattern, body)
                                        codes_found.extend(digit_matches)

                                        # Patrón 2: Buscar en formato JSON
                                        try:
                                            json_data = json.loads(body)

                                            # Buscar recursivamente en JSON
                                            def find_codes(obj):
                                                codes = []
                                                if isinstance(obj, dict):
                                                    for value in obj.values():
                                                        codes.extend(find_codes(value))
                                                elif isinstance(obj, list):
                                                    for item in obj:
                                                        codes.extend(find_codes(item))
                                                elif isinstance(obj, str) and re.match(r'^\d{4,6}$', obj):
                                                    codes.append(obj)
                                                return codes

                                            json_codes = find_codes(json_data)
                                            codes_found.extend(json_codes)
                                        except:
                                            pass

                                        # Filtrar códigos válidos
                                        valid_codes = [code for code in codes_found if code != "000000"]

                                        if valid_codes:
                                            # Tomar el primer código válido
                                            code = valid_codes[0]
                                            print(f"✅ CÓDIGO SMS ENCONTRADO: {code}")
                                            return code
                                        else:
                                            print("   ⚠️ Se encontraron códigos pero ninguno válido")

                                    except Exception as e:
                                        print(f"   ❌ Error obteniendo respuesta: {e}")
                                        continue

                    except json.JSONDecodeError:
                        continue
                    except Exception as e:
                        print(f"   ⚠️ Error procesando log: {e}")
                        continue

                # Esperar antes del siguiente intento
                wait_time = 2
                print(f"   ⏳ Esperando {wait_time} segundos...")
                time.sleep(wait_time)

            except Exception as e:
                print(f"⚠️ Error en intento {attempt + 1}: {e}")
                time.sleep(2)

    except Exception as e:
        print(f"❌ Error general obteniendo código SMS: {e}")

    print(f"🔄 No se pudo obtener código SMS, usando código de respaldo: {FALLBACK_CODE}")
    return FALLBACK_CODE