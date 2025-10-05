import random
import csv   

products = [
    "whole milk", "yogurt", "tropical fruit", "pip fruit", "root vegetables",
    "citrus fruit", "sausage", "pastry", "soda", "rolls/buns", "bottled water",
    "chicken", "beef", "canned beer", "newspapers", "curd", "butter", "coffee",
    "bottled beer", "shopping bags", "frozen vegetables", "whipped/sour cream",
    "margarine", "domestic eggs", "fruit/vegetable juice", "brown bread",
    "white bread", "ham", "cheese", "pork"
]
common_pairs = [
    ("whole milk", "yogurt"),
    ("soda", "chips"),
    ("rolls/buns", "sausage"),
    ("bottled water", "fruit/vegetable juice")
]
transactions = []
for i in range(200):
    n_items = random.randint(2, 5)
    items = random.sample(products, n_items)
    
    if random.random() < 0.5: # generating a common pair with 50% chance
        items += list(random.choice(common_pairs))
    transactions.append(list(set(items)))  # cleaning data by removing duplicates

with open("fake_grocery_dataset.csv", mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Transaction", "Items"])
    for idx, items in enumerate(transactions, 1):
        writer.writerow([idx, ",".join(items)])
print("dataset saved as 'fake_grocery_dataset.csv'")