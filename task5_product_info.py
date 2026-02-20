# task5_product_info.py

def task5():
    products = []

    for i in range(3):
        name = input("Enter product name: ")
        price = input("Enter price: ")
        products.append((name, price))

    with open("products.txt", "w") as file:
        for name, price in products:
            file.write(f"{name} | {price}\n")

    print("Task 5 Output:")
    with open("products.txt", "r") as file:
        for line in file:
            print(line.strip())

if __name__ == "__main__":
    task5()
