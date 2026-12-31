from collections import defaultdict

def generate_daily_report(processed_shipments):
    total = len(processed_shipments)
    if total == 0:
        print("POLARCHAIN DAILY REPORT\nTotal shipments: 0\nHigh-risk percentage: 0%")
        return

    risk_counts = {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0, "LOW": 0}
    city_temps = defaultdict(list)
    attention = []

    for s in processed_shipments:
        risk = s["risk"]
        risk_counts[risk] = risk_counts.get(risk, 0) + 1
        city_temps[s["city"]].append(s["temperature"])
        if risk in ("HIGH", "CRITICAL"):
            attention.append(s["shipment_id"])

    high_risk_pct = round((len(attention) / total) * 100)

    print("POLARCHAIN DAILY REPORT")
    print(f"Total shipments: {total}\n")
    print("Risk summary:")
    for level in ("CRITICAL", "HIGH", "MEDIUM", "LOW"):
        print(f"{level}: {risk_counts[level]}")

    print("\nCity summary:")
    for city, temps in city_temps.items():
        avg_t = round(sum(temps) / len(temps), 2)
        label = "shipment" if len(temps) == 1 else "shipments"
        print(f"{city}: {len(temps)} {label} (avg temp: {avg_t})")

    print("\nShipments requiring attention:")
    for sid in attention:
        print(sid)
    print(f"\nHigh-risk percentage: {high_risk_pct}%")

# Sample test
processed_shipments = [
    {"shipment_id": "SH001", "city": "Bangalore", "risk": "CRITICAL", "temperature": 9.5},
    {"shipment_id": "SH002", "city": "Coimbatore", "risk": "LOW", "temperature": 4.0},
    {"shipment_id": "SH003", "city": "Hyderabad", "risk": "MEDIUM", "temperature": 5.5},
    {"shipment_id": "SH004", "city": "Bangalore", "risk": "HIGH", "temperature": 9.0},
]
generate_daily_report(processed_shipments)