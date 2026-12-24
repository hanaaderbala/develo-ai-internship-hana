import pandas as pd
from explore import analyze_data, generate_charts


def test_row_count():
    df = pd.DataFrame({"score": [70, 80, 90]})
    results = analyze_data(df)
    assert results["row_count"] == 3


def test_missing_values():
    df = pd.DataFrame({"score": [70, None, 90]})
    results = analyze_data(df)
    assert results["missing_values"]["score"] == 1


def test_column_types():
    df = pd.DataFrame({"score": [70, 80, 90]})
    results = analyze_data(df)
    assert str(results["column_types"]["score"]) == "int64"


def test_summary_statistics():
    df = pd.DataFrame({"score": [70, 80, 90]})
    results = analyze_data(df)
    assert results["summary"].loc["mean", "score"] == 80


def test_generate_charts(tmp_path):
    df = pd.DataFrame({
        "math": [70, 80, 90],
        "reading": [75, 85, 95],
    })

    generate_charts(df, tmp_path)

    assert (tmp_path / "distribution.png").is_file()
    assert (tmp_path / "correlation.png").is_file()
    assert (tmp_path / "average_scores.png").is_file()