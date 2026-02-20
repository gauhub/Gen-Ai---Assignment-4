# task4_summary_report.py

def task4():
    with open("sales_data.txt", "r") as file:
        sales = [int(line.strip()) for line in file.readlines()]

    total = sum(sales)
    highest = max(sales)
    lowest = min(sales)
    average = total / len(sales)

    print("Task 4 Output:")
    print("Total Sales:", total)
    print("Highest Sale:", highest)
    print("Lowest Sale:", lowest)
    print("Average Sale:", average)

if __name__ == "__main__":
    task4()
