from collections import defaultdict

def summarize_shipments(readings):
    grouped = defaultdict(list)
    for r in readings:
        grouped[r["shipment_id"]].append(r["temperature"])

    summary = {}
    for shipment_id, temps in grouped.items():
        safe = sum(1 for t in temps if 2.0 <= t <= 8.0)
        unsafe = len(temps) - safe
        summary[shipment_id] = {
            "total_readings": len(temps),
            "avg_temp": round(sum(temps) / len(temps), 2),
            "max_temp": max(temps),
            "min_temp": min(temps),
            "safe_readings": safe,
            "unsafe_readings": unsafe,
        }
    return summary

# Sample test
readings = [
    {"shipment_id": "SH001", "temperature": 5.0},
    {"shipment_id": "SH001", "temperature": 9.0},
    {"shipment_id": "SH001", "temperature": 6.0},
    {"shipment_id": "SH002", "temperature": 4.0},
    {"shipment_id": "SH002", "temperature": 3.0},
    {"shipment_id": "SH003", "temperature": 10.0},
]

summary = summarize_shipments(readings)
for sid, stats in summary.items():
    print(f"SHIPMENT {sid}")
    print(f"Total readings: {stats['total_readings']}")
    print(f"Average: {stats['avg_temp']}")
    print(f"Maximum: {stats['max_temp']}")
    print(f"Minimum: {stats['min_temp']}")
    print(f"Safe readings: {stats['safe_readings']}")
    print(f"Unsafe readings: {stats['unsafe_readings']}\n")