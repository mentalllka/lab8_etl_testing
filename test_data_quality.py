import great_expectations as ge

from etl_pipeline import ETLPipeline


def test_data_quality():
    """Проверяем качество данных с помощью Great Expectations."""
    pipeline = ETLPipeline()
    pipeline.run_pipeline("data/raw_data.csv")
    df = ge.from_pandas(pipeline.transformed_data)

    print("🧪 Проверяем качество данных...")
    expected_columns = [
        "id", "name", "age", "salary", "department", "join_date",
        "experience_years", "salary_category",
    ]
    assert df.expect_table_columns_to_match_ordered_list(expected_columns).success
    assert df.expect_column_values_to_be_unique("id").success
    assert df.expect_column_values_to_not_be_null("id").success
    assert df.expect_column_values_to_not_be_null("name").success
    assert df.expect_column_values_to_not_be_null("salary").success
    assert df.expect_column_values_to_be_between("age", 18, 70).success
    assert df.expect_column_values_to_be_between("salary", 10000, 200000).success
    assert df.expect_column_values_to_be_in_set(
        "department", ["IT", "HR", "Finance"]
    ).success

    results = df.validate()
    assert results["success"] is True
    print("✅ Все проверки качества данных пройдены!")
    return results
