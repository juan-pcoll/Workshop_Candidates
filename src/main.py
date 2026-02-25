from extract import extract_data
from transform import transform_data
from load import load_to_sqlserver
from analysis import (
    hires_by_technology,
    hires_by_year,
    hires_by_seniority,
    technology_success_rate,
    hired_by_country,
    hire_rate
)
from visualizations import (
    plot_hires_by_technology,
    plot_hires_by_year,
    plot_hires_by_seniority,
    plot_hired_by_country,
    plot_technology_success_rate
)

import os


def run_etl():
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_path = os.path.join(BASE_DIR, "data", "raw", "candidates.csv")

    server = "localhost\\SQLEXPRESS"
    database = "ETL_Workshop"

    print("Running ETL...")
    df = extract_data(data_path)
    tables = transform_data(df)
    load_to_sqlserver(server, database, tables)
    print("ETL completed.")


def show_kpis():
    while True:
        print("KPI MENU")
        print("Please select the KPI you want to see")
        print("1: Hires by Technology")
        print("2: Hires by Year")
        print("3: Hires by Seniority")
        print("4: Hired by country")
        print("5: Technology Success rate")
        print("6: Hire Rate")
        print("7: Back")

        option = input("Select option: ")

        if option == "1":
            print(hires_by_technology())
        elif option == "2":
            print(hires_by_year())
        elif option == "3":
            print(hires_by_seniority())
        elif option == "4":
            print(hired_by_country())
        elif option == "5":
            print(technology_success_rate())
        elif option == "6":
            print(hire_rate())
        elif option == "7":
            break
        else:
            print("Invalid option")

def show_visualizations():
    while True:
        print("\nVISUALIZATION MENU")
        print("1: Hires by Technology")
        print("2: Hires by Year")
        print("3: Hires by Seniority")
        print("4: Hired by Country")
        print("5: Technology Success Rate")
        print("6: Back")
        option = input("Select option: ")

        if option == "1":
            plot_hires_by_technology()
        elif option == "2":
            plot_hires_by_year()
        elif option == "3":
            plot_hires_by_seniority()
        elif option == "4":
            plot_hired_by_country()
        elif option == "5":
            plot_technology_success_rate()
        elif option == "6":
            break
        else:
            print("Invalid option")

def main():
    while True:
        print("\nCandidates Run")
        print("1: Run ETL")
        print("2: Show KPIs")
        print("3: KPIs Visualization ")
        print("4: Exit")

        choice = input("Choose option: ")

        if choice == "1":
            run_etl()
        elif choice == "2":
            show_kpis()
        elif choice == "3":
            show_visualizations()
        elif choice == "4":
            print("Goodbye")
            break
        else:
            print("Invalid option")


if __name__ == "__main__":
    main()