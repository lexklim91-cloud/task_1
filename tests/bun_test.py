import pytest
from praktikum.bun import Bun


class TestBun:
    

    """Проверка: get_name возвращает правильное название"""
    @pytest.mark.parametrize("name, price, expected_name", [
        ("Краторная булка N-200i", 1255.0, "Краторная булка N-200i"),
        ("Флюоресцентная булка R2-D3", 988.0, "Флюоресцентная булка R2-D3")

    ])
    def test_get_name_returns_correct_name(self, name, price, expected_name):
       
        bun = Bun(name, price)
        assert bun.get_name() == expected_name and isinstance(bun.get_name(), str)

   
    """Проверка: get_name возвращает правильную цену"""
    @pytest.mark.parametrize("name, price, expected_price", [
        ("Краторная булка N-200i", 1255.0, 1255.0),
        ("Флюоресцентная булка R2-D3", 988.0, 988.0),

    ])
    def test_get_price_returns_correct_price(self, name, price, expected_price):
        
        bun = Bun(name, price)
        assert bun.get_price() == expected_price and isinstance(bun.get_price(), float)


 