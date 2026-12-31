def classify_temperature(readings):
    counts = {"SAFE": 0, "WARM": 0, "FREEZING": 0}
    classified = []

    for record in readings:
        temp = record["temperature"]
        item = dict(record)

        if temp < 2.0:
            item["temperature_status"] = "FREEZING"
            item["alert_message"] = "Critical: Temperature below safe range"
        elif temp <= 8.0:
            item["temperature_status"] = "SAFE"
            item["alert_message"] = "Temperature normal"
        else:
            item["temperature_status"] = "WARM"
            item["alert_message"] = "Warning: Temperature above safe range"

        counts[item["temperature_status"]] += 1
        classified.append(item)

    return classified, counts

# Sample test
readings = [
    {"event_id": "EV401", "temperature": 5.0},
    {"event_id": "EV402", "temperature": 9.5},
    {"event_id": "EV403", "temperature": 1.5},
    {"event_id": "EV404", "temperature": 8.0},
    {"event_id": "EV405", "temperature": 2.0},
]

classified, counts = classify_temperature(readings)
for r in classified:
    print(f"{r['event_id']} - {r['temperature_status']}")
print(f"\nTotal safe readings: {counts['SAFE']}")
print(f"Total warm readings: {counts['WARM']}")
print(f"Total freezing readings: {counts['FREEZING']}")