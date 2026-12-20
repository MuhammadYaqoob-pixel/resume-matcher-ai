
import pytest

from src.matcher.taxonomy.normalizer import extract_skills


def test_python_alias():
    result = extract_skills("I know Python3")
    assert "python" in result["canonical_skills"]


def test_sklearn_alias():
    result = extract_skills("I use sklearn")
    assert "scikit-learn" in result["canonical_skills"]


def test_nodejs_alias():
    result = extract_skills("I use Node.js")
    assert "nodejs" in result["canonical_skills"]


def test_cpp_punctuation():
    result = extract_skills("I know C++")
    assert "cpp" in result["canonical_skills"]


def test_csharp_punctuation():
    result = extract_skills("I know C#")
    assert "csharp" in result["canonical_skills"]


def test_dotnet_punctuation():
    result = extract_skills("I use .NET")
    assert "dotnet" in result["canonical_skills"]


def test_go_false_positive_google():
    result = extract_skills("I use Google Sheets")
    assert "go" not in result["canonical_skills"]


def test_r_false_positive_react():
    result = extract_skills("I use React")
    assert "r" not in result["canonical_skills"]


def test_golang_detection():
    result = extract_skills("I develop using Golang")
    assert "go" in result["canonical_skills"]


def test_empty_text():
    result = extract_skills("")
    assert result["canonical_skills"] == []


def test_duplicate_skills():
    result = extract_skills("Python Python3 python")
    assert result["canonical_skills"].count("python") == 1


def test_multiple_skills():
    result = extract_skills("Python, Docker, SQL")
    assert set(result["canonical_skills"]) == {
        "python", "docker", "sql"
    }


def test_case_insensitive():
    result = extract_skills("PYTHON and DOCKER")
    assert "python" in result["canonical_skills"]
    assert "docker" in result["canonical_skills"]


def test_matched_aliases():
    result = extract_skills("I use sklearn")
    assert "sklearn" in result["matched_aliases"]["scikit-learn"]


def test_unrelated_text():
    result = extract_skills("I am a hardworking student")
    assert result["canonical_skills"] == []


def test_sorted_skills():
    result = extract_skills("SQL, Python, Docker")
    assert result["canonical_skills"] == sorted(
        result["canonical_skills"]
    )


def test_invalid_input():
    with pytest.raises(TypeError):
        extract_skills(None)


def test_google_sheets_does_not_match_go():
    result = extract_skills("Google Sheets and good leadership")
    assert "go" not in result["canonical_skills"]


def test_react_does_not_match_r():
    result = extract_skills("React developer")
    assert "r" not in result["canonical_skills"]


def test_c_programming():
    result = extract_skills("C programming")
    assert "c" in result["canonical_skills"]


def test_ai_engineer():
    result = extract_skills("AI engineer")
    assert "artificial-intelligence" in result["canonical_skills"]
