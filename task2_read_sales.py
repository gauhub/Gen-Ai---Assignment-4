# task2_read_sales.py

def task2():
    print("Task 2 Output:")

    # Read entire file
    with open("sales_data.txt", "r") as file:
        print("Using read():")
        print(file.read())

    # Read first line
    with open("sales_data.txt", "r") as file:
        print("Using readline():")
        print(file.readline().strip())

    # Read all lines and convert to integers
    with open("sales_data.txt", "r") as file:
        lines = file.readlines()
        sales = [int(line.strip()) for line in lines]
        print("Using readlines():")
        print(sales)

if __name__ == "__main__":
    task2()
