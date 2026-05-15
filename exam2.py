import pandas as pd


data = {
    "id": [1, 2, 3, 4, 5],
    "name": ["Laptop", "Mouse", "Keyboard", "Monitor", "USB"],
    "price": [1200, 50, 80, 300, 20],
    "quantity": [5, 10, 8, 3, 20]
}


df = pd.DataFrame(data)


df["total"] = df["price"] * df["quantity"]


df.to_csv("products.csv", index=False)

print("Save products.csv successfully")


products = pd.read_csv("products.csv")


print("\n===== ALL PRODUCTS =====")
print(products)


print("\n===== PRODUCTS WITH PRICE > 100 =====")

result = products[products["price"] > 100]

print(result)


inventory_value = 0

for i in range(len(products)):
    inventory_value = inventory_value + (
        products.loc[i, "price"] * products.loc[i, "quantity"]
    )

print("\nTotal inventory value:", inventory_value)
