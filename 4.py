products = {
    "Ноутбук": {"price": 50000, "sold": 15},
    "Мышь": {"price": 1000, "sold": 45},
    "Клавиатура": {"price": 2500, "sold": 30},
    "Монитор": {"price": 30000, "sold": 8}
}

best_sold_item = max(products, key=lambda x: products[x]["sold"])
print(f"Самый продаваемый товар: {best_sold_item}")

total_revenue = sum(item["price"] * item["sold"] for item in products.values())
print(f"Общая выручка магазина: {total_revenue}")

best_revenue_item = max(
    products,
    key=lambda x: products[x]["price"] * products[x]["sold"]
)
best_revenue_value = products[best_revenue_item]["price"] * products[best_revenue_item]["sold"]
print(f"Товар с наибольшей выручкой: {best_revenue_item} ({best_revenue_value})")
