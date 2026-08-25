import pytest
from unittest.mock import Mock, patch
from praktikum.burger import Burger


class TestBurger:
    
 
    "Проверяет установку булочки и None"
    def test_set_buns(self):
        burger = Burger()
        
        # Проверяем установку булочки
        mock_bun = Mock()
        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun
        
        # Проверяем установку None
        burger.set_buns(None)
        assert burger.bun is None

    
    "Проверяет добавление ингредиентов"
    def test_add_ingredient(self):
        burger = Burger()
        mock_ingredient = Mock()
        
        # Добавляем один ингредиент
        burger.add_ingredient(mock_ingredient)
        assert burger.ingredients == [mock_ingredient]
        
        # Добавляем второй ингредиент
        mock_ingredient2 = Mock()
        burger.add_ingredient(mock_ingredient2)
        assert burger.ingredients == [mock_ingredient, mock_ingredient2]
        
        # Добавляем дубликат
        burger.add_ingredient(mock_ingredient)
        assert burger.ingredients == [mock_ingredient, mock_ingredient2, mock_ingredient]


    "Проверяет удаление ингредиентов"
    def test_remove_ingredient(self):
        burger = Burger()
        mock_ingredient1 = Mock()
        mock_ingredient2 = Mock()
        mock_ingredient3 = Mock()
        
        burger.add_ingredient(mock_ingredient1)
        burger.add_ingredient(mock_ingredient2)
        burger.add_ingredient(mock_ingredient3)
        
        # Удаляем средний
        burger.remove_ingredient(1)
        assert burger.ingredients == [mock_ingredient1, mock_ingredient3]
        
        # Удаляем первый
        burger.remove_ingredient(0)
        assert burger.ingredients == [mock_ingredient3]
        
        # Удаляем последний
        burger.remove_ingredient(0)
        assert burger.ingredients == []


    "Проверяет перемещение ингредиентов"
    def test_move_ingredient(self):
        burger = Burger()
        mock_ingredient1 = Mock()
        mock_ingredient2 = Mock()
        mock_ingredient3 = Mock()
        
        burger.add_ingredient(mock_ingredient1)
        burger.add_ingredient(mock_ingredient2)
        burger.add_ingredient(mock_ingredient3)
        
        # Перемещаем вперед
        burger.move_ingredient(2, 0)
        assert burger.ingredients == [mock_ingredient3, mock_ingredient1, mock_ingredient2]
        
        # Перемещаем назад
        burger.move_ingredient(0, 2)
        assert burger.ingredients == [mock_ingredient1, mock_ingredient2, mock_ingredient3]
        
        # Перемещаем на ту же позицию
        original = burger.ingredients.copy()
        burger.move_ingredient(1, 1)
        assert burger.ingredients == original


    "Проверяет расчет цены"
    def test_get_price(self):
        burger = Burger()
        
        # Цена с булочкой
        mock_bun = Mock()
        mock_bun.get_price.return_value = 100.0
        burger.set_buns(mock_bun)
        assert burger.get_price() == 200.0
        
        # Цена с ингредиентами
        mock_ingredient1 = Mock()
        mock_ingredient1.get_price.return_value = 50.0
        mock_ingredient2 = Mock()
        mock_ingredient2.get_price.return_value = 30.0
        burger.add_ingredient(mock_ingredient1)
        burger.add_ingredient(mock_ingredient2)
        assert burger.get_price() == 280.0
        
        # Цена с нулевыми ингредиентами
        burger = Burger()
        burger.set_buns(mock_bun)
        mock_zero1 = Mock()
        mock_zero1.get_price.return_value = 0.0
        mock_zero2 = Mock()
        mock_zero2.get_price.return_value = 0.0
        burger.add_ingredient(mock_zero1)
        burger.add_ingredient(mock_zero2)
        assert burger.get_price() == 200.0

    "Проверяет ошибку при расчете цены без булочки"
    def test_get_price_no_bun(self):
        burger = Burger()
        mock_ingredient = Mock()
        burger.add_ingredient(mock_ingredient)
        
        with pytest.raises(AttributeError):
            burger.get_price()


    "Проверяет формирование чека"
    def test_get_receipt(self):
        burger = Burger()
        
        # Чек только с булочкой
        mock_bun = Mock()
        mock_bun.get_name.return_value = "black bun"
        mock_bun.get_price.return_value = 100.0
        burger.set_buns(mock_bun)
        expected = "(==== black bun ====)\n(==== black bun ====)\n\nPrice: 200.0"
        assert burger.get_receipt() == expected
        
        # Чек с ингредиентами
        mock_ingredient1 = Mock()
        mock_ingredient1.get_type.return_value = "filling"
        mock_ingredient1.get_name.return_value = "cutlet"
        mock_ingredient1.get_price.return_value = 100.0
        mock_ingredient2 = Mock()
        mock_ingredient2.get_type.return_value = "sauce"
        mock_ingredient2.get_name.return_value = "chili"
        mock_ingredient2.get_price.return_value = 30.0
        burger.add_ingredient(mock_ingredient1)
        burger.add_ingredient(mock_ingredient2)
        expected = "(==== black bun ====)\n= filling cutlet =\n= sauce chili =\n(==== black bun ====)\n\nPrice: 330.0"
        assert burger.get_receipt() == expected
        
        # Чек с другой булочкой
        burger = Burger()
        mock_bun2 = Mock()
        mock_bun2.get_name.return_value = "white bun"
        mock_bun2.get_price.return_value = 80.0
        burger.set_buns(mock_bun2)
        mock_ingredient3 = Mock()
        mock_ingredient3.get_type.return_value = "filling"
        mock_ingredient3.get_name.return_value = "chicken"
        mock_ingredient3.get_price.return_value = 120.0
        burger.add_ingredient(mock_ingredient3)
        expected = "(==== white bun ====)\n= filling chicken =\n(==== white bun ====)\n\nPrice: 280.0"
        assert burger.get_receipt() == expected

    "Проверяет ошибку при получении чека без булочки"
    def test_get_receipt_no_bun(self):
        burger = Burger()
        mock_ingredient = Mock()
        burger.add_ingredient(mock_ingredient)
        
        with pytest.raises(AttributeError):
            burger.get_receipt()


    "Проверяет создание бургера с замоканным Bun через patch"
    @patch('praktikum.burger.Bun')
    def test_burger_with_patched_bun(self, mock_bun_class):
        mock_bun_instance = Mock()
        mock_bun_instance.get_name.return_value = "patched bun"
        mock_bun_instance.get_price.return_value = 200.0
        mock_bun_class.return_value = mock_bun_instance
        
        burger = Burger()
        burger.set_buns(mock_bun_instance)
        
        assert burger.bun.get_name() == "patched bun"
        assert burger.bun.get_price() == 200.0


    "Проверяет, что методы get_price вызываются"
    def test_price_methods_called(self):
        burger = Burger()
        
        mock_bun = Mock()
        mock_bun.get_price.return_value = 100.0
        burger.set_buns(mock_bun)
        
        mock_ingredient = Mock()
        mock_ingredient.get_price.return_value = 50.0
        burger.add_ingredient(mock_ingredient)
        
        burger.get_price()
        
        mock_bun.get_price.assert_called()
        mock_ingredient.get_price.assert_called()


    "Проверяет комплексный сценарий"
    def test_complex_scenario(self):
        burger = Burger()
        
        mock_bun = Mock()
        mock_bun.get_name.return_value = "black bun"
        mock_bun.get_price.return_value = 100.0
        burger.set_buns(mock_bun)
        
        mock_ingredient1 = Mock()
        mock_ingredient2 = Mock()
        mock_ingredient3 = Mock()
        
        burger.add_ingredient(mock_ingredient1)
        burger.add_ingredient(mock_ingredient2)
        burger.add_ingredient(mock_ingredient3)
        
        burger.remove_ingredient(1)
        burger.move_ingredient(0, 1)
        
        assert burger.ingredients == [mock_ingredient3, mock_ingredient1]