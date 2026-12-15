
import csv

with open("Products.csv", "r") as file:
    data = list(csv.DictReader(file))

# a) Read and b) Print each row
print("Product Details:")
for row in data:
    print(row["ProductName"], row["Category"],
          row["Price"], row["Quantity"])

# c) Total number of rows
print("\nTotal Products:", len(data))

# d) Products priced above 500
count = 0
for row in data:
    if float(row["Price"]) > 500:
        count += 1

print("Products above 500:", count)

# e) Average price
total = 0
for row in data:
    total += float(row["Price"])

average = total / len(data)
print("Average Price:", average)

# f) Products belonging to a specific category
category = input("\nEnter category: ")

print("Products in", category, ":")
for row in data:
    if row["Category"].lower() == category.lower():
        print(row["ProductName"])

# g) Total quantity in stock
quantity = 0
for row in data:
    quantity += int(row["Quantity"])

print("Total Stock Quantity:", quantity)
