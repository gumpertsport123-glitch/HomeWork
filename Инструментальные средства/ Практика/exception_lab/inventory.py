# inventory.py
# Модуль управления складом. Содержит намеренные ошибки.
class Product:
    """Товар на складе."""
    def __init__(self, name: str, price: float, quantity: int):
        if not name:
            raise ValueError("Название товара не может быть пустым")
        if price < 0:
            raise ValueError("Цена не может быть отрицательной")
        if quantity < 0:
            raise ValueError("Количество не может быть отрицательным")
        self.name = name
        self.price = price
        self.quantity = quantity

    def __repr__(self):
        return f"Product({self.name!r}, price={self.price}, qty={self.quantity})"


class Inventory:
    """Склад."""
    def __init__(self):
        self._products = {}

    def add_product(self, product: Product) -> None:
        """Добавляет товар. Если товар с таким именем уже есть — увеличивает количество."""
        if product.name in self._products:
            self._products[product.name].quantity += product.quantity
        else:
            self._products[product.name] = product

    def remove_product(self, name: str, quantity: int) -> None:
        """Удаляет указанное количество товара. ОШИБКА: не проверяет наличие товара."""
        product = self._products[name]  # KeyError, если товара нет
        product.quantity -= quantity  # может уйти в минус
        if product.quantity == 0:
            del self._products[name]

    def get_total_value(self) -> float:
        """Возвращает общую стоимость склада."""
        return sum(p.price * p.quantity for p in self._products.values())

    def get_product(self, name: str) -> Product:
        """Возвращает товар по имени."""
        return self._products[name]  # KeyError, если товара нет

    def apply_discount(self, name: str, percent: float) -> None:
        """Применяет скидку к товару. ОШИБКА: не проверяет percent."""
        product = self._products[name]
        product.price = product.price * (1 - percent / 100)

    def load_from_file(self, path: str) -> None:
        """Загружает товары из файла. ОШИБКА: не обрабатывает отсутствие файла."""
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                name, price, qty = line.strip().split(",")
                self.add_product(Product(name, float(price), int(qty)))
