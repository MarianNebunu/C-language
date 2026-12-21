from Classes import get_house, get_name, print_information, Max 
 
def test_max():
    assert Max(2,3) == 3
    assert Max(2,2) == 0
    assert Max(99, 0) == 99