from test_urban_routes import TestUrbanRoutes


def run_tests():
    """Ejecutar todos los tests manualmente"""
    test_class = TestUrbanRoutes()

    try:
        test_class.setup_class()

        # Ejecutar tests en orden
        tests = [
            test_class.test_01_set_route,
            test_class.test_02_select_comfort_tariff,
            test_class.test_03_fill_phone_number,
            test_class.test_04_confirm_phone_code,
            test_class.test_05_add_credit_card,
            test_class.test_06_add_driver_message,
            test_class.test_07_request_blanket_and_tissues,
            test_class.test_08_add_ice_creams,
            test_class.test_09_request_taxi_and_confirm
        ]

        for i, test in enumerate(tests, 1):
            print(f"\n{'=' * 50}")
            print(f"Ejecutando Test {i}/9")
            print(f"{'=' * 50}")
            try:
                test()
                print(f"✅ Test {i} COMPLETADO EXITOSAMENTE")
            except Exception as e:
                print(f"❌ Test {i} FALLÓ: {e}")
                break
        else:
            print(f"\n🎉 TODOS LOS 9 TESTS COMPLETADOS EXITOSAMENTE!")

    except Exception as e:
        print(f"❌ Error general: {e}")
    finally:
        test_class.teardown_class()


if __name__ == "__main__":
    run_tests()