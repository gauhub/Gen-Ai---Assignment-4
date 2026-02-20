# file_handling_assignment.py

import task1_write_sales
import task2_read_sales
import task3_append_sales
import task4_summary_report
import task5_product_info
import task6_safe_read
import task7_discount_report

def main():
    print("Running All Tasks Sequentially...\n")
    task1_write_sales.task1()
    task2_read_sales.task2()
    task3_append_sales.task3()
    task4_summary_report.task4()
    # Task 5, 6, 7 require user input. Uncomment if needed:
    # task5_product_info.task5()
    # task6_safe_read.task6()
    # task7_discount_report.task7()

if __name__ == "__main__":
    main()
