import subprocess
import sys


def run_all_tests():
    """Последовательно запускаем три набора тестов."""
    print("🚀 Запускаем все тесты ETL-пайплайна...")
    test_files = ["tests/test_etl.py", "test_data_quality.py", "test_performance.py"]
    results = []

    for test_file in test_files:
        print(f"\n📋 Запускаем {test_file}...")
        result = subprocess.run(
            [sys.executable, "-m", "pytest", test_file, "-v", "-s"],
            text=True,
        )
        passed = result.returncode == 0
        print(f"{'✅' if passed else '❌'} {test_file} - {'ПРОЙДЕН' if passed else 'ПРОВАЛЕН'}")
        results.append(passed)

    passed_suites = sum(results)
    total_suites = len(results)
    print(f"\n🎯 ИТОГ: {passed_suites}/{total_suites} наборов тестов пройдено")
    if passed_suites == total_suites:
        print("🎉 Все тесты успешно пройдены!")
        return True
    print("💥 Некоторые тесты не пройдены. Проверьте ошибки.")
    return False


if __name__ == "__main__":
    raise SystemExit(0 if run_all_tests() else 1)
