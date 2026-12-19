import csv
import numpy as np
import matplotlib.pyplot as plt

group_no = 12


def clean_code(text):
    return text.strip().upper()


def get_rates():
    rates = {
        "USD": 270.0 + group_no,
        "EUR": 300.0,
        "PKR": 1.0
    }
    return rates


def save_rates(rates):
    file = open("rates.csv", "w", newline="")
    writer = csv.writer(file)
    writer.writerow(["currency", "rate"])
    for curr in rates:
        writer.writerow([curr, rates[curr]])
    file.close()


def load_rates():
    file = open("rates.csv", "r")
    reader = csv.DictReader(file)
    rates = {}
    for row in reader:
        curr = clean_code(row["currency"])
        rates[curr] = float(row["rate"])
    file.close()
    return rates


def pkr_to_foreign(pkr_amount, foreign_exchange_rate):
    foreign_amount = round(pkr_amount / foreign_exchange_rate, 2)
    return foreign_amount


def foreign_to_pkr(foreign_amount, pkr_exchange_rate):
    pkr_amount = round(foreign_amount * pkr_exchange_rate, 2)
    return pkr_amount


def make_sample_records(rates):
    records = []

    for i in range(1, 33):
        if i % 2 == 1:
            curr = "USD"
            gross_pkr = float(i * 3000)
            foreign_amount = pkr_to_foreign(gross_pkr, rates[curr])
            rec_type = "PKR_TO_FX"
        else:
            curr = "EUR"
            foreign_amount = float(i * 10)
            gross_pkr = foreign_to_pkr(foreign_amount, rates[curr])
            rec_type = "FX_TO_PKR"

        records.append({
            "id": i,
            "type": rec_type,
            "currency": curr,
            "rate": rates[curr],
            "foreign_amount": foreign_amount,
            "gross_pkr": gross_pkr,
            "net_pkr": gross_pkr,
        })

    return records


def save_records(records):
    file = open("conversions.csv", "w", newline="")
    writer = csv.writer(file)
    writer.writerow(["id", "type", "currency", "rate", "foreign_amount", "gross_pkr", "net_pkr"])
    for i in records:
        writer.writerow([
            i["id"], i["type"], i["currency"], i["rate"],
            i["foreign_amount"], i["gross_pkr"], i["net_pkr"]
        ])
    file.close()


def load_records():
    file = open("conversions.csv", "r")
    reader = csv.DictReader(file)
    records = []
    for row in reader:
        rec = {
            "id": int(row["id"]),
            "type": row["type"],
            "currency": clean_code(row["currency"]),
            "rate": float(row["rate"]),
            "foreign_amount": float(row["foreign_amount"]),
            "gross_pkr": float(row["gross_pkr"]),
            "net_pkr": float(row["net_pkr"])
        }
        records.append(rec)
    file.close()
    return records


def numpy_stats(records):
    net_pkr_list = []
    for i in records:
        net_pkr_list.append(i["net_pkr"])

    arr = np.array(net_pkr_list)
    total = float(np.sum(arr))
    avg = float(np.mean(arr))
    high = float(np.max(arr))
    low = float(np.min(arr))
    return total, avg, high, low


def make_report(rates, records, total, avg, high, low):
    file = open("report.txt", "w")
    file.write("Currency Exchange Report - Group 12\n")
    file.write("------------------------------------\n")
    file.write("USD Rate: " + str(rates["USD"]) + "\n")
    file.write("EUR Rate: " + str(rates["EUR"]) + "\n")
    file.write("PKR Rate: " + str(rates["PKR"]) + "\n")
    file.write("Total Records: " + str(len(records)) + "\n")
    file.write("Total Net PKR: " + str(round(total, 2)) + "\n")
    file.write("Average Net PKR: " + str(round(avg, 2)) + "\n")
    file.write("Highest Net PKR: " + str(round(high, 2)) + "\n")
    file.write("Lowest Net PKR: " + str(round(low, 2)) + "\n")
    file.close()


def make_charts(records):
    usd_total = 0.0
    eur_total = 0.0
    for r in records:
        if r["currency"] == "USD":
            usd_total = usd_total + r["net_pkr"]
        if r["currency"] == "EUR":
            eur_total = eur_total + r["net_pkr"]

    # Chart 1
    plt.figure()
    plt.bar(["USD", "EUR"], [usd_total, eur_total])
    plt.title("Total Net PKR by Currency")
    plt.xlabel("Currency")
    plt.ylabel("Net PKR")
    plt.savefig("bar_chart.png")
    plt.close()

    # Chart 2
    ids = []
    net_pkr = []
    for i in records:
        ids.append(i["id"])
        net_pkr.append(i["net_pkr"])

    plt.figure()
    plt.plot(ids, net_pkr)
    plt.title("Net PKR Trend")
    plt.xlabel("Record Number")
    plt.ylabel("Net PKR")
    plt.savefig("line_chart.png")
    plt.close()