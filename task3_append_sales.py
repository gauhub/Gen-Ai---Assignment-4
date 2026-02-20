# task3_append_sales.py

def task3():
    new_sales = [5000, 2500, 1700]

    # Append new sales
    with open("sales_data.txt", "a") as file:
        for sale in new_sales:
            file.write(str(sale) + "\n")

    # Reopen and print updated file
    with open("sales_data.txt", "r") as file:
        data = file.readlines()
        print("Task 3 Output:")
        print("".join(data))
        print("Total lines:", len(data))

if __name__ == "__main__":
    task3()
