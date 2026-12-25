import time

from etl_pipeline import ETLPipeline


def test_performance():
    """Проверяем время выполнения ETL."""
    pipeline = ETLPipeline()
    start_time = time.time()
    result = pipeline.run_pipeline("data/raw_data.csv")
    execution_time = time.time() - start_time
    print(f"⏱️ Время выполнения ETL: {execution_time:.2f} секунд")
    assert execution_time < 5, f"ETL выполняется слишком долго: {execution_time:.2f} секунд"
    assert len(result) == 7
    print("✅ Тест производительности пройден!")
    return execution_time


def test_memory_usage():
    """Проверяем объём памяти преобразованной таблицы."""
    pipeline = ETLPipeline()
    pipeline.run_pipeline("data/raw_data.csv")
    memory_usage = pipeline.transformed_data.memory_usage(deep=True).sum()
    print(f"💾 Использование памяти: {memory_usage} байт")
    assert memory_usage < 10000, f"Слишком большое использование памяти: {memory_usage} байт"
    print("✅ Тест использования памяти пройден!")
    return memory_usage
