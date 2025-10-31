import subprocess
import sys


def run_tests():
    """Ejecutar todas las pruebas"""
    print("🚀 INICIANDO PRUEBAS DE URBAN ROUTES")
    print("=" * 50)

    result = subprocess.run([
        sys.executable, "-m", "pytest",
        "test_urban_routes.py",
        "-v",
        "-s",
        "--tb=short"
    ])

    return result.returncode


if __name__ == "__main__":
    exit_code = run_tests()
    sys.exit(exit_code)