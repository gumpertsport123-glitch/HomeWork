# inventory_fixed.py
class InventoryError(Exception):
    """Базовое исключение для ошибок склада."""
    pass


class ProductNotFoundError(InventoryError):
    """Товар не найден."""
    pass


class InsufficientQuantityError(InventoryError):
    """Недостаточно товара на складе."""
    pass


class InvalidDiscountError(InventoryError):
    """Некорректная скидка."""
    pass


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
    def __init__(self):
        self._products = {}

    def add_product(self, product: Product) -> None:
        if not isinstance(product, Product):
            raise TypeError("Можно добавлять только объекты Product")
        if product.name in self._products:
            self._products[product.name].quantity += product.quantity
        else:
            self._products[product.name] = product

    def remove_product(self, name: str, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("Количество должно быть положительным")
        product = self.get_product(name)
        if product.quantity < quantity:
            raise InsufficientQuantityError(
                f"Недостаточно товара {name!r}: запрошено {quantity}, "
                f"в наличии {product.quantity}"
            )
        product.quantity -= quantity
        if product.quantity == 0:
            del self._products[name]

    def get_total_value(self) -> float:
        return sum(p.price * p.quantity for p in self._products.values())

    def get_product(self, name: str) -> Product:
        if name not in self._products:
            raise ProductNotFoundError(f"Товар {name!r} не найден на складе")
        return self._products[name]

    def apply_discount(self, name: str, percent: float) -> None:
        if not (0 <= percent <= 100):
            raise InvalidDiscountError(
                f"Скидка должна быть от 0 до 100%, получено {percent}"
            )
        product = self.get_product(name)
        product.price = product.price * (1 - percent / 100)

    def load_from_file(self, path: str) -> None:
        try:
            with open(path, "r", encoding="utf-8") as f:
                for line_num, line in enumerate(f, start=1):
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        name, price_str, qty_str = line.split(",")
                        price = float(price_str)
                        qty = int(qty_str)
                        self.add_product(Product(name.strip(), price, qty))
                    except ValueError as e:
                        raise ValueError(
                            f"Ошибка в строке {line_num} файла {path!r}: {e}"
                        ) from e
        except FileNotFoundError as e:
            raise InventoryError(f"Файл {path!r} не найден") from e
