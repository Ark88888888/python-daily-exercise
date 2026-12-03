from utils import parse_amount

def test_normal_number():
    assert parse_amount('35.5') == 35.5

def test_empty_string():
    assert parse_amount('') is None

def test_spaces():
    assert parse_amount('  12.0 ') == 12.0

def test_non_numeric():
    assert parse_amount('abc') is None




from utils import count_aeiou

def test_normal():
    assert count_aeiou('nishinalideren') == 6

def test_empty():
    assert count_aeiou('') == 0

def test_spaces2():
    assert count_aeiou('  nishi  na li de ren  ') == 6

def test_non():
    assert count_aeiou('你是哪里的人') == 0



