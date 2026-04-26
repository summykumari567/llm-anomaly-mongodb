from app.detector import detect_anomalies
from app.llm_report import generate_report
from app.db import reports_collection

def run(device_id):
    anomalies = detect_anomalies(device_id)

    if not anomalies:
        print("No anomalies found")
        return

    report = generate_report(anomalies)

    reports_collection.insert_one({
        "device_id": device_id,
        "report": report,
        "anomalies": anomalies
    })

    print("\n=== REPORT ===\n")
    print(report)


if __name__ == "__main__":
    device_id = input("Enter device_id: ")
    run(device_id)