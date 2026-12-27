from app import calculate_average, check_result, get_grade

def test_average():
    assert calculate_average([80, 90, 70]) == 80

def test_pass():
    assert check_result(75) == "Fail"

def test_fail():
    assert check_result(40) == "Fail"

def test_grade():
    assert get_grade(85) == "A"