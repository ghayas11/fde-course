# Q01
from orders import grade


def test_grade_49_fails():
    assert grade(49) == "Fail"


def test_grade_50_passes():
    assert grade(50) == "Pass"


def test_grade_51_passes():
    assert grade(51) == "Pass"


# Q02


def test_grade_49_fails():
    assert grade(49) == "Fail"


def test_grade_50_passes():
    assert grade(50) == "Pass"


def test_grade_51_passes():
    assert grade(51) == "Pass"


# Q03

from orders import clean_email


def test_clean_email_cleans_messy_input():
    assert clean_email("  Noor@Example.COM ") == "noor@example.com"


def test_clean_email_blank_raises():
    with pytest.raises(ValueError, match="blank"):
        clean_email("   ")


def test_clean_email_no_at_raises():
    with pytest.raises(ValueError, match="@"):
        clean_email("noor.example.com")
