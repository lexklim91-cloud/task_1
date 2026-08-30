import pytest
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.burger import Burger




@pytest.fixture
def burger():
    """Фикстура: создает пустой бургер"""
    return Burger()

@pytest.fixture
def bun():
    """Фикстура: создает булочку"""
    return Bun("black bun", 100.0)

@pytest.fixture
def ingredients():
    """Фикстура: создает список ингредиентов"""
    return [
        Ingredient("filling", "cutlet", 100.0),
        Ingredient("sauce", "chili", 30.0),
        Ingredient("filling", "cheese", 50.0)
        ]