# check_fixed.py
from inventory_fixed import (
    Inventory, Product,
    InventoryError, ProductNotFoundError, InsufficientQuantityError, InvalidDiscountError
)


def main():
    inv = Inventory()
    inv.add_product(Product("Хлеб", 50, 10))
    inv.add_product(Product("Молоко", 80, 5))
    test_cases = [
        ("Удаление несуществующего товара", lambda: inv.remove_product("Сыр", 1)),
        ("Удаление больше, чем есть", lambda: inv.remove_product("Хлеб", 100)),
        ("Неверная скидка", lambda: inv.apply_discount("Хлеб", 150)),
        ("Загрузка несуществующего файла", lambda: inv.load_from_file("nonexistent.csv")),
    ]
    for description, action in test_cases:
        try:
            action()
            print(f"{description}: OK (ошибки не было)")
        except ProductNotFoundError as e:
            print(f"{description}: ProductNotFoundError — {e}")
        except InsufficientQuantityError as e:
            print(f"{description}: InsufficientQuantityError — {e}")
        except InvalidDiscountError as e:
            print(f"{description}: InvalidDiscountError — {e}")
        except InventoryError as e:
            print(f"{description}: InventoryError — {e}")
        except ValueError as e:
            print(f"{description}: ValueError — {e}")


if __name__ == "__main__":
    main()
