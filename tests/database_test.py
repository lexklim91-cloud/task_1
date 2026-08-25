import pytest
from praktikum.database import Database
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.burger import Burger
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


class TestDatabase:

    # ============ ТЕСТЫ КОНСТРУКТОРА И ДАННЫХ ============
    
    """Проверка: база данных инициализируется с правильными данными"""
    def test_database_initialization(self):
        db = Database()
        
        # Проверяем структуру
        assert hasattr(db, 'buns')
        assert hasattr(db, 'ingredients')
        assert isinstance(db.buns, list)
        assert isinstance(db.ingredients, list)
        
        # Проверяем количество
        assert len(db.buns) == 3
        assert len(db.ingredients) == 6
        
        # Проверяем типы объектов
        for bun in db.buns:
            assert isinstance(bun, Bun)
        for ingredient in db.ingredients:
            assert isinstance(ingredient, Ingredient)

    """Проверка: булочки имеют правильные названия и цены"""
    def test_database_correct_buns_data(self):
        db = Database()
        
        expected_buns = [
            ("black bun", 100),
            ("white bun", 200),
            ("red bun", 300)
        ]
        
        for i, (expected_name, expected_price) in enumerate(expected_buns):
            assert db.buns[i].get_name() == expected_name
            assert db.buns[i].get_price() == expected_price

    """Проверка: ингредиенты имеют правильные типы, названия и цены"""
    def test_database_correct_ingredients_data(self):
        db = Database()
        
        expected_ingredients = [
            (INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
            (INGREDIENT_TYPE_SAUCE, "sour cream", 200),
            (INGREDIENT_TYPE_SAUCE, "chili sauce", 300),
            (INGREDIENT_TYPE_FILLING, "cutlet", 100),
            (INGREDIENT_TYPE_FILLING, "dinosaur", 200),
            (INGREDIENT_TYPE_FILLING, "sausage", 300)
        ]
        
        for i, (expected_type, expected_name, expected_price) in enumerate(expected_ingredients):
            assert db.ingredients[i].get_type() == expected_type
            assert db.ingredients[i].get_name() == expected_name
            assert db.ingredients[i].get_price() == expected_price

    # ============ ТЕСТЫ available_buns ============

    """Проверка: available_buns возвращает правильный список булочек"""
    def test_available_buns(self):
        db = Database()
        buns = db.available_buns()
        
        assert isinstance(buns, list)
        assert len(buns) == 3
        assert buns is db.buns  # возвращает тот же объект
        
        # Проверяем содержимое
        expected_names = ["black bun", "white bun", "red bun"]
        for i, bun in enumerate(buns):
            assert isinstance(bun, Bun)
            assert bun.get_name() == expected_names[i]

    # ============ ТЕСТЫ available_ingredients ============

    """Проверка: available_ingredients возвращает правильный список ингредиентов"""
    def test_available_ingredients(self):
        db = Database()
        ingredients = db.available_ingredients()
        
        assert isinstance(ingredients, list)
        assert len(ingredients) == 6
        assert ingredients is db.ingredients  # возвращает тот же объект
        
        # Проверяем содержимое
        expected_types = [
            INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_SAUCE,
            INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_FILLING
        ]
        expected_names = ["hot sauce", "sour cream", "chili sauce", "cutlet", "dinosaur", "sausage"]
        
        for i, ingredient in enumerate(ingredients):
            assert isinstance(ingredient, Ingredient)
            assert ingredient.get_type() == expected_types[i]
            assert ingredient.get_name() == expected_names[i]

    # ============ ТЕСТЫ НА РАЗДЕЛЕНИЕ ПО ТИПАМ ============

    """Проверка: ингредиенты правильно разделены по типам"""
    def test_ingredients_by_type(self):
        db = Database()
        
        sauces = [ing for ing in db.ingredients if ing.get_type() == INGREDIENT_TYPE_SAUCE]
        fillings = [ing for ing in db.ingredients if ing.get_type() == INGREDIENT_TYPE_FILLING]
        
        assert len(sauces) == 3
        assert len(fillings) == 3
        
        expected_sauces = ["hot sauce", "sour cream", "chili sauce"]
        expected_fillings = ["cutlet", "dinosaur", "sausage"]
        
        for i, sauce in enumerate(sauces):
            assert sauce.get_name() == expected_sauces[i]
        for i, filling in enumerate(fillings):
            assert filling.get_name() == expected_fillings[i]

    # ============ ТЕСТЫ НА МУТАБЕЛЬНОСТЬ ============

    """Проверка: списки можно изменять и изменения отражаются в методах"""
    def test_mutability(self):
        db = Database()
        original_buns_len = len(db.buns)
        original_ingredients_len = len(db.ingredients)
        
        # Добавляем новые объекты
        db.buns.append(Bun("new bun", 400))
        db.ingredients.append(Ingredient(INGREDIENT_TYPE_SAUCE, "new sauce", 400))
        
        # Проверяем изменения
        assert len(db.buns) == original_buns_len + 1
        assert len(db.ingredients) == original_ingredients_len + 1
        assert len(db.available_buns()) == original_buns_len + 1
        assert len(db.available_ingredients()) == original_ingredients_len + 1
        
        assert db.buns[-1].get_name() == "new bun"
        assert db.ingredients[-1].get_name() == "new sauce"

    # ============ СКВОЗНЫЕ ТЕСТЫ С BURGER ============

    """Проверка: данные из базы можно использовать в бургере"""
    def test_database_with_burger(self):
        db = Database()
        burger = Burger()
        
        # Берем булочку и ингредиенты из базы
        bun = db.available_buns()[0]
        ingredient1 = db.available_ingredients()[0]  # hot sauce
        ingredient2 = db.available_ingredients()[3]  # cutlet
        
        burger.set_buns(bun)
        burger.add_ingredient(ingredient1)
        burger.add_ingredient(ingredient2)
        
        assert burger.bun == bun
        assert len(burger.ingredients) == 2
        assert burger.ingredients[0] == ingredient1
        assert burger.ingredients[1] == ingredient2
        # 100*2 (булочка) + 100 (соус) + 100 (начинка) = 400
        assert burger.get_price() == 400

    # ============ ТЕСТЫ НА ИЗОЛИРОВАННОСТЬ ============

    """Проверка: разные экземпляры базы данных не влияют друг на друга"""
    def test_databases_independent(self):
        db1 = Database()
        db2 = Database()
        
        # Изменяем первую базу
        db1.buns.append(Bun("special bun", 999))
        
        # Вторая база не изменилась
        assert len(db2.buns) == 3
        assert db2.buns[-1].get_name() != "special bun"
        
        # Первая база изменилась
        assert len(db1.buns) == 4
        assert db1.buns[-1].get_name() == "special bun"

    # ============ ТЕСТЫ НА ИДЕМПОТЕНТНОСТЬ ============

    """Проверка: многократные вызовы возвращают одинаковый результат"""
    def test_idempotence(self):
        db = Database()
        
        buns1 = db.available_buns()
        buns2 = db.available_buns()
        buns3 = db.available_buns()
        
        ingredients1 = db.available_ingredients()
        ingredients2 = db.available_ingredients()
        ingredients3 = db.available_ingredients()
        
        assert buns1 == buns2 == buns3
        assert len(buns1) == 3
        assert ingredients1 == ingredients2 == ingredients3
        assert len(ingredients1) == 6