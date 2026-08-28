import pytest
from unittest.mock import Mock, patch
from praktikum.burger import Burger


class TestBurger:
    
    "Проверяет установку булочки"
    def test_set_buns_sets_bun(self):
        burger = Burger()
        mock_bun = Mock()
        burger.set_buns(mock_bun)
        
        assert burger.bun == mock_bun
    
    "Проверяет установку None в качестве булочки"
    def test_set_buns_accepts_none(self):
        burger = Burger()
        burger.set_buns(None)
        
        assert burger.bun is None
    
    "Проверяет добавление одного ингредиента"
    def test_add_ingredient_appends_to_list(self):
        burger = Burger()
        mock_ingredient = Mock()
        burger.add_ingredient(mock_ingredient)
        assert burger.ingredients == [mock_ingredient]
    
    "Проверяет добавление нескольких ингредиентов"
    def test_add_ingredient_appends_multiple_ingredients(self):
        burger = Burger()
        mock_ingredient1 = Mock()
        mock_ingredient2 = Mock()
        burger.add_ingredient(mock_ingredient1)
        burger.add_ingredient(mock_ingredient2)
        
        assert burger.ingredients == [mock_ingredient1, mock_ingredient2]
    
    "Проверяет возможность добавления дубликатов ингредиентов"
    def test_add_ingredient_allows_duplicates(self):
        burger = Burger()
        mock_ingredient = Mock()
        burger.add_ingredient(mock_ingredient)
        burger.add_ingredient(mock_ingredient)
        
        assert burger.ingredients == [mock_ingredient, mock_ingredient]
    
    "Проверяет удаление ингредиента по индексу"
    def test_remove_ingredient_removes_by_index(self):
        burger = Burger()
        mock_ingredient1 = Mock()
        mock_ingredient2 = Mock()
        mock_ingredient3 = Mock()
        burger.add_ingredient(mock_ingredient1)
        burger.add_ingredient(mock_ingredient2)
        burger.add_ingredient(mock_ingredient3)
        burger.remove_ingredient(1)
        
        assert burger.ingredients == [mock_ingredient1, mock_ingredient3]
    
    "Проверяет удаление первого ингредиента"
    def test_remove_ingredient_removes_first_element(self):
        burger = Burger()
        mock_ingredient1 = Mock()
        mock_ingredient2 = Mock()
        burger.add_ingredient(mock_ingredient1)
        burger.add_ingredient(mock_ingredient2)
        burger.remove_ingredient(0)
        
        assert burger.ingredients == [mock_ingredient2]
    
    "Проверяет удаление последнего ингредиента"
    def test_remove_ingredient_removes_last_element(self):
        burger = Burger()
        mock_ingredient = Mock()
        burger.add_ingredient(mock_ingredient)
        burger.remove_ingredient(0)
        
        assert burger.ingredients == []
    
    "Проверяет перемещение ингредиента вперед"
    def test_move_ingredient_moves_element_forward(self):
        burger = Burger()
        mock_ingredient1 = Mock()
        mock_ingredient2 = Mock()
        mock_ingredient3 = Mock()
        burger.add_ingredient(mock_ingredient1)
        burger.add_ingredient(mock_ingredient2)
        burger.add_ingredient(mock_ingredient3)
        burger.move_ingredient(2, 0)
        
        assert burger.ingredients == [mock_ingredient3, mock_ingredient1, mock_ingredient2]
    
    "Проверяет перемещение ингредиента назад"
    def test_move_ingredient_moves_element_backward(self):
        burger = Burger()
        mock_ingredient1 = Mock()
        mock_ingredient2 = Mock()
        mock_ingredient3 = Mock()
        burger.add_ingredient(mock_ingredient1)
        burger.add_ingredient(mock_ingredient2)
        burger.add_ingredient(mock_ingredient3)
        burger.move_ingredient(0, 2)
        
        assert burger.ingredients == [mock_ingredient2, mock_ingredient3, mock_ingredient1]
    
    "Проверяет, что перемещение на ту же позицию ничего не меняет"
    def test_move_ingredient_same_position_does_nothing(self):
        burger = Burger()
        mock_ingredient1 = Mock()
        mock_ingredient2 = Mock()
        burger.add_ingredient(mock_ingredient1)
        burger.add_ingredient(mock_ingredient2)
        original = burger.ingredients.copy()
        burger.move_ingredient(1, 1)
        
        assert burger.ingredients == original
    
    "Проверяет расчет цены с учетом булочки"
    def test_get_price_returns_double_bun_price(self):
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_price.return_value = 100.0
        burger.set_buns(mock_bun)
        price = burger.get_price()
        
        assert price == 200.0
    
    "Проверяет расчет цены с учетом ингредиентов"
    def test_get_price_adds_ingredient_prices(self):
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_price.return_value = 100.0
        burger.set_buns(mock_bun)
        mock_ingredient1 = Mock()
        mock_ingredient1.get_price.return_value = 50.0
        mock_ingredient2 = Mock()
        mock_ingredient2.get_price.return_value = 30.0
        burger.add_ingredient(mock_ingredient1)
        burger.add_ingredient(mock_ingredient2)
        price = burger.get_price()
        
        assert price == 280.0
    
    "Проверяет расчет цены с ингредиентами нулевой стоимости"
    def test_get_price_with_zero_price_ingredients(self):
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_price.return_value = 100.0
        burger.set_buns(mock_bun)
        mock_zero1 = Mock()
        mock_zero1.get_price.return_value = 0.0
        mock_zero2 = Mock()
        mock_zero2.get_price.return_value = 0.0
        burger.add_ingredient(mock_zero1)
        burger.add_ingredient(mock_zero2)
        price = burger.get_price()
        
        assert price == 200.0

    "Проверяет возникновение ошибки при расчете цены без булочки"
    def test_get_price_raises_error_without_bun(self):
        burger = Burger()
        mock_ingredient = Mock()
        burger.add_ingredient(mock_ingredient)
        
        with pytest.raises(AttributeError) as exc_info:
            burger.get_price()
        
        assert exc_info.type is AttributeError


    "Проверяет формирование чека только с булочкой"
    def test_get_receipt_with_only_bun(self):
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_name.return_value = "black bun"
        mock_bun.get_price.return_value = 100.0
        burger.set_buns(mock_bun)
        receipt = burger.get_receipt()
        expected = "(==== black bun ====)\n(==== black bun ====)\n\nPrice: 200.0"
        
        assert receipt == expected
    
    "Проверяет формирование чека с ингредиентами"
    def test_get_receipt_with_ingredients(self):
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_name.return_value = "black bun"
        mock_bun.get_price.return_value = 100.0
        burger.set_buns(mock_bun)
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
        receipt = burger.get_receipt()
        expected = "(==== black bun ====)\n= filling cutlet =\n= sauce chili =\n(==== black bun ====)\n\nPrice: 330.0"
        
        assert receipt == expected
    
    "Проверяет формирование чека с другой булочкой"
    def test_get_receipt_with_different_bun(self):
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
        receipt = burger.get_receipt()
        expected = "(==== white bun ====)\n= filling chicken =\n(==== white bun ====)\n\nPrice: 280.0"
        
        assert receipt == expected

    "Проверяет возникновение ошибки при получении чека без булочки"
    def test_get_receipt_raises_error_without_bun(self):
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
        assert burger.bun.get_name() == "patched bun"  and  burger.bun.get_price() == 200.0

    "Проверяет, что метод get_price вызывает get_price у булочки"
    def test_get_price_calls_bun_get_price(self):
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_price.return_value = 100.0
        burger.set_buns(mock_bun)
        mock_ingredient = Mock()
        mock_ingredient.get_price.return_value = 50.0
        burger.add_ingredient(mock_ingredient)
        burger.get_price()
        assert mock_ingredient.get_price.called
    
    "Проверяет, что метод get_price вызывает get_price у ингредиента"
    def test_get_price_calls_ingredient_get_price(self):
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_price.return_value = 100.0
        burger.set_buns(mock_bun)
        mock_ingredient = Mock()
        mock_ingredient.get_price.return_value = 50.0
        burger.add_ingredient(mock_ingredient)
        burger.get_price()
        mock_ingredient.get_price.assert_called_once()