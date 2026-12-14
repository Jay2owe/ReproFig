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


def test_offline_tutorial(tmp_path, monkeypatch):
    from pathlib import Path
    guide = Path(__file__).resolve().parents[1] / "README.md"
    text = guide.read_text(encoding="utf8").split("## Practice with synthetic data", 1)[1]
    example = text.split("```python", 1)[1].split("```", 1)[0]
    monkeypatch.chdir(tmp_path)
    namespace = {}
    exec(example, namespace)
    assert not list(tmp_path.iterdir())
    table = namespace["table"]
    assert table.row_count == 6 and table.verify()


def test_workflow_guide(tmp_path, monkeypatch):
    from pathlib import Path

    guide = Path(__file__).resolve().parents[1] / 'README.md'
    section = guide.read_text(encoding="utf8").split('## Verify and export a source table', 1)[1]
    code = section.split("```python", 1)[1].split("```", 1)[0]
    monkeypatch.chdir(tmp_path)
    ns = {}

    exec(code, ns)
    csv, = tmp_path.glob("*.csv")
    assert len(pd.read_csv(csv)) == len(ns["df"]) == 6
