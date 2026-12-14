import pytest
from src.matcher import compare_text, extract_skills

def test_skill_extraction():
    assert extract_skills("Python, SQL and Power BI") == ["power bi", "python", "sql"]

def test_matching():
    result = compare_text("Python and pandas", "Need Python, pandas and SQL")
    assert "python" in result["matched_skills"]
    assert "sql" in result["missing_skills"]
    assert 0 <= result["similarity"] <= 1

def test_empty_input():
    with pytest.raises(ValueError): compare_text("", "Python developer")
