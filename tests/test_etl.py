import sqlite3

import pandas as pd

from etl_pipeline import ETLPipeline


class TestETLPipeline:
    def setup_method(self):
        self.pipeline = ETLPipeline()
        self.test_file = "data/raw_data.csv"

    def test_extract(self):
        data = self.pipeline.extract(self.test_file)
        assert data is not None
        assert len(data) == 7
        expected_columns = ["id", "name", "age", "salary", "department", "join_date"]
        assert list(data.columns) == expected_columns

    def test_transform(self):
        self.pipeline.extract(self.test_file)
        data = self.pipeline.transform()
        assert "experience_years" in data.columns
        assert "salary_category" in data.columns
        assert all(name == name.strip() for name in data["name"])
        assert set(data["salary_category"]).issubset({"Низкая", "Средняя", "Высокая"})
        assert data["experience_years"].tolist() == [4, 5, 6, 3, 9, 2, 4]

    def test_load(self, tmp_path):
        db_path = tmp_path / "employees.db"
        self.pipeline.run_pipeline(self.test_file, db_path=str(db_path))
        with sqlite3.connect(db_path) as conn:
            db_data = pd.read_sql("SELECT * FROM employees", conn)
        assert len(db_data) == 7
        assert "experience_years" in db_data.columns

    def test_data_quality(self):
        self.pipeline.extract(self.test_file)
        data = self.pipeline.transform()
        assert data["id"].notna().all()
        assert data["name"].notna().all()
        assert data["salary"].notna().all()
        assert (data["salary"] > 0).all()
        assert data["age"].between(18, 70).all()
