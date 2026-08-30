import pytest
from praktikum.ingredient import Ingredient


class TestIngredient:


    """Проверка: get_type возвращает правильный тип ингредиента"""
    @pytest.mark.parametrize("ingredient_type, name, price, expected_type", [
        ("filling", "cutlet", 100.0, "filling"),
        ("sauce", "chili", 30.0, "sauce"),
        ("filling", "cheese", 50.0, "filling"),
    ])
    def test_get_type_returns_correct_type(self, ingredient_type, name, price, expected_type):
        
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.get_type() == expected_type
        assert isinstance(ingredient.get_type(), str)

    """Проверка: get_name возвращает правильное название ингредиента"""
    @pytest.mark.parametrize("ingredient_type, name, price, expected_name", [
        ("filling", "cutlet", 100.0, "cutlet"),
        ("sauce", "chili", 30.0, "chili"),
        ("filling", "cheese", 50.0, "cheese"),
        ("sauce", "", 20.0, ""),
    ])
    def test_get_name_returns_correct_name(self, ingredient_type, name, price, expected_name):
        
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.get_name() == expected_name
        assert isinstance(ingredient.get_name(), str)

    """Проверка: get_price возвращает правильную цену ингредиента"""
    @pytest.mark.parametrize("ingredient_type, name, price, expected_price", [
        ("filling", "cutlet", 100.0, 100.0),
        ("sauce", "chili", 30.5, 30.5),
        ("filling", "cheese", 0.0, 0.0),
        ("sauce", "mustard", -20.0, -20.0),
    ])
    def test_get_price_returns_correct_price(self, ingredient_type, name, price, expected_price):
        
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.get_price() == expected_price
        assert isinstance(ingredient.get_price(), float)