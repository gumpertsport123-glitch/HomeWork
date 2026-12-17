# check_inventory.py
from inventory import Product, Inventory

inv = Inventory()
inv.add_product(Product("Хлеб", 50, 10))
inv.add_product(Product("Молоко", 80, 5))
print("Товары:", inv._products)
print("Общая стоимость:", inv.get_total_value())

# Проверка ошибок (раскомментируйте по одной и запускайте)
 inv.remove_product("Сыр", 1)          # KeyError: товара нет
# inv.remove_product("Хлеб", 100)       # количество уходит в минус
# inv.get_product("Сыр")                # KeyError
# inv.apply_discount("Хлеб", 150)       # цена становится отрицательной
# inv.load_from_file("nonexistent.csv") # FileNotFoundError
