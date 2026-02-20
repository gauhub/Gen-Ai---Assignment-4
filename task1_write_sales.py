# task1_write_sales.py

def task1():
    sales = [1200, 450, 980, 1500, 3000]

    # Write sales to file
    with open("sales_data.txt", "w") as file:
        for sale in sales:
            file.write(str(sale) + "\n")

    # Reopen and print contents
    with open("sales_data.txt", "r") as file:
        print("Task 1 Output:")
        print(file.read())

if __name__ == "__main__":
    task1()
