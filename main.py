"""
Main CLI entry point for the Economic Indicator Calculator and Inflation Tracker
"""

from economy.indicators import GDPIndicator
from economy.inflation import InflationCalculator
from economy.forecast import EconomicForecaster
from economy.report import ReportGenerator
from economy.utils import DatabaseManager, InputValidator
from ui_helper import flush


def main():
    db = DatabaseManager()

    while True:
        print("\n=== Economic Indicator Calculator ===")
        print("1. Calculate Inflation Rate")
        print("2. Analyze Purchasing Power")
        print("3. Add GDP Data and Analyze Recession")
        print("4. Forecast Future Economic Values")
        print("5. Generate Report")
        print("6. Calculate Cost of Living Adjustment (COLA)")
        print("7. Convert Nominal to Real Value")
        print("8. Exit")

        choice = input("\nSelect an option: ").strip()

        if choice == "1":
            try:
                year1 = InputValidator.get_year("Enter base year: ")
                year2 = InputValidator.get_year("Enter comparison year: ")
                price1 = float(input(f"Enter price in {year1}: "))
                price2 = float(input(f"Enter price in {year2}: "))
                if price1 <= 0 or price2 <= 0:
                    print("Prices must be positive numbers greater than zero.")
                    return

                inflation = InflationCalculator.calculate_inflation(price1, price2)
                print(f"Inflation rate from {year1} to {year2}: {inflation:.2f}%")

                db.insert_record("inflation", {
                    'from': year1,
                    'to': year2,
                    'rate': inflation
                })

            except Exception as e:
                print(f"Error: {e}")
            finally:
                input("\nPress Enter to continue...")
                flush()

        elif choice == "2":
            try:
                amount = float(input("Enter base amount: "))
                inflation_rate = float(input("Enter inflation rate (%): "))
                years = int(input("Enter number of years: "))
                new_value = InflationCalculator.calculate_purchasing_power(amount, inflation_rate, years)
                print(f"Purchasing power adjusted value: {new_value:.2f}")
            except Exception as e:
                print(f"Error: {e}")
            finally:
                input("\nPress Enter to continue...")
                flush()

        elif choice == "3":
            try:
                year = InputValidator.get_year("Enter year: ")
                gdp = float(input("Enter GDP value: "))

                existing_years = [record['year'] for record in db.get_all_data()["gdp"]]
                if year in existing_years:
                    print(f"GDP data for the year {year} already exists.")
                    return

                db.insert_record("gdp", {'year': year, 'value': gdp})

                if GDPIndicator.is_recession(db.get_all_data()["gdp"]):
                    print("Recession warning: 2 or more consecutive years of declining GDP.")
                else:
                    print("No recession detected.")

            except Exception as e:
                print(f"Error: {e}")
            finally:
                input("\nPress Enter to continue...")
                flush()

        elif choice == "4":
            try:
                key = input("Forecast data key (e.g., 'GDP'): ").strip().lower()
                table_data = db.get_all_data().get(key)
                if not table_data:
                    print(f"No data found for key: {key}")
                    return
                forecast = EconomicForecaster.forecast(table_data)
                print(f"Forecasted next value: {forecast:.2f}")
            except Exception as e:
                print(f"Error: {e}")
            finally:
                input("\nPress Enter to continue...")
                flush()

        elif choice == "5":
            try:
                all_data = db.get_all_data()
                ReportGenerator.generate(all_data)
            except Exception as e:
                print(f"Error: {e}")
            finally:
                input("\nPress Enter to continue...")
                flush()
        elif choice == "6":
            # Cost of Living Adjustment
            try:
                current_salary = float(input("Enter current salary: "))
                inflation_rate = float(input("Enter expected inflation rate (%): "))
                years = int(input("Enter number of years: "))
                adjusted_salary = current_salary * ((1 + inflation_rate / 100) ** years)
                print(f"Adjusted salary needed to maintain purchasing power: {adjusted_salary:.2f}")
            except Exception as e:
                print(f"Error: {e}")
            finally:
                input("\nPress Enter to continue...")
                flush()

        elif choice == "7":
            # Nominal to Real Value
            try:
                nominal_amount = float(input("Enter nominal amount: "))
                inflation_rate = float(input("Enter inflation rate (%): "))
                years = int(input("Enter number of years: "))
                real_value = nominal_amount / ((1 + inflation_rate / 100) ** years)
                print(f"Real (inflation-adjusted) value: {real_value:.2f}")
            except Exception as e:
                print(f"Error: {e}")
            finally:
                input("\nPress Enter to continue...")
                flush()
                
        elif choice == "8":
            print("Exiting... Data is automatically saved using TinyDB.")
            break

        else:
            print("Invalid choice. Try again.")
            input("\nPress Enter to continue...")
            flush()


if __name__ == "__main__":
    main()
