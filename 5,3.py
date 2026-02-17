import copy

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __repr__(self):
        return f"{self.name} ({self.price} тг)"

class Order:
    def __init__(self, delivery_cost, payment_method):
        self.products = []
        self.delivery_cost = delivery_cost
        self.discounts = 0
        self.payment_method = payment_method

    def add_product(self, product):
        self.products.append(product)

    def clone(self):
        """Глубокое клонирование (Терең көшіру)"""
        return copy.deepcopy(self)

    def __str__(self):
        return (f"Тапсырыс: {self.products}\n"
                f"Жеткізу: {self.delivery_cost}, Жеңілдік: {self.discounts}, "
                f"Төлем түрі: {self.payment_method}")

# Тест
base_order = Order(1500, "Карта")
base_order.add_product(Product("Смартфон", 250000))

# Клондау (базалық тапсырысты шаблон ретінде қолдану)
new_order = base_order.clone()
new_order.payment_method = "Қолма-қол"
new_order.add_product(Product("Қап (Case)", 5000))

print("Базалық тапсырыс:")
print(base_order)
print("\nКлондалған жаңа тапсырыс:")
print(new_order)
#Prototype (Прототип) нөлден бастап құрастырмай,
# дайын тұрған "эталон" объектіні көшіру арқылы жаңасын жасау.