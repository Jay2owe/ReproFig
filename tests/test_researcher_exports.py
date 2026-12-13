"""Examples of the public tabular export contract."""
import pandas as pd


def test_result_export(tmp_path):
    from reprofig.tables import table_from_data
    result = table_from_data([{"mouse": "001", "group": "NA", "score": 2}])
    assert result.to_dataframe().mouse[0] == "001"
    assert result.to_dataframe().group[0] == "NA"
    path = tmp_path / "results.csv"
    result.to_csv(path)
    frame = result.to_dataframe()
    saved = pd.read_csv(path, dtype=str, keep_default_na=False)
    assert list(saved.columns) == list(frame.columns)
    assert saved.values.tolist() == frame.fillna("").astype(str).values.tolist()
    assert result.to_dataframe() is not frame
