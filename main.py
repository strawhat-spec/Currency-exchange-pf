import config


def print_rates(rates):
    print("\n--- Rates (PKR) ---")
    print("USD:", rates["USD"])
    print("EUR:", rates["EUR"])
    print("PKR:", rates["PKR"])


rates = config.get_rates()
config.save_rates(rates)
rates = config.load_rates()

records = config.make_sample_records(rates)
config.save_records(records)
records = config.load_records()

while True:
    print("\n=== Currency Exchange Menu (Group 12) ===")
    print("1. Show rates")
    print("2. Convert PKR to USD/EUR")
    print("3. Convert USD/EUR to PKR")
    print("4. Update USD or EUR rate")
    print("5. Show NumPy stats and save report")
    print("6. Make charts")
    print("7. Exit")

    choice = input("Enter choice: ").strip()

    if choice == "1":
        print_rates(rates)

    elif choice == "2":
        print_rates(rates)
        curr = config.clean_code(input("Enter currency (USD/EUR): "))
        if curr == "USD" or curr == "EUR":
            pkr_amount = float(input("Enter PKR amount: "))
            foreign_amount = config.pkr_to_foreign(pkr_amount, rates[curr])
            print("Converted:", foreign_amount, curr)

            rec = {
                "id": len(records) + 1,
                "type": "PKR_TO_FX",
                "currency": curr,
                "rate": rates[curr],
                "foreign_amount": foreign_amount,
                "gross_pkr": pkr_amount,
                "net_pkr": pkr_amount
            }
            records.append(rec)
            config.save_records(records)
        else:
            print("Wrong currency! Only USD or EUR.")

    elif choice == "3":
        print_rates(rates)
        curr = config.clean_code(input("Enter currency (USD/EUR): "))
        if curr == "USD" or curr == "EUR":
            foreign_amount = float(input("Enter foreign amount: "))
            pkr_amount = config.foreign_to_pkr(foreign_amount, rates[curr])
            print("Converted:", pkr_amount, "PKR")

            rec = {
                "id": len(records) + 1,
                "type": "FX_TO_PKR",
                "currency": curr,
                "rate": rates[curr],
                "foreign_amount": foreign_amount,
                "gross_pkr": pkr_amount,
                "net_pkr": pkr_amount
            }
            records.append(rec)
            config.save_records(records)
        else:
            print("Wrong currency! Only USD or EUR.")

    elif choice == "4":
        print_rates(rates)
        curr = config.clean_code(input("Which rate to update (USD/EUR)? "))
        if curr == "USD" or curr == "EUR":
            new_rate = float(input("Enter new rate: "))
            rates[curr] = new_rate
            config.save_rates(rates)
            print("Rate updated!")
        else:
            print("PKR rate cannot be changed.")

    elif choice == "5":
        total, avg, high, low = config.numpy_stats(records)
        print("Total Net PKR:", round(total, 2))
        print("Average Net PKR:", round(avg, 2))
        print("Highest Net PKR:", round(high, 2))
        print("Lowest Net PKR:", round(low, 2))
        config.make_report(rates, records, total, avg, high, low)
        print("Report saved in report.txt")

    elif choice == "6":
        config.make_charts(records)
        print("Charts saved: bar_chart.png and line_chart.png")

    elif choice == "7":
        print("Program closed.")
        break

    else:
        print("Invalid choice.")