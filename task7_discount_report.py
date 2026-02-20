# task7_discount_report.py

def task7():
    prices = {
        "Mouse": 500,
        "Keyboard": 800,
        "Monitor": 7000,
        "Pendrive": 400,
        "Camera": 5000
    }

    discount = float(input("Enter discount percentage: "))

    total_discounted = 0
    count = len(prices)

    with open("discount_report.txt", "w") as file:
        file.write("Product | Original Price | Discounted Price\n")

        for product, price in prices.items():
            discounted_price = price - (price * discount / 100)
            total_discounted += discounted_price
            file.write(f"{product} | {price} | {discounted_price}\n")

        avg_discounted = total_discounted / count
        file.write(f"\nTotal Items: {count}\n")
        file.write(f"Average Discounted Price: {avg_discounted}\n")

    print("Task 7 Output:")
    with open("discount_report.txt", "r") as file:
        print(file.read())

if __name__ == "__main__":
    task7()
