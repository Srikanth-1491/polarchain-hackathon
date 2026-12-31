def analyze_sensor_data(sensor_data):
    total_records = len(sensor_data)
    if total_records == 0:
        print("Total sensor records: 0")
        print("Unique shipments: 0")
        print("Average temperature: unavailable")
        print("Maximum temperature: unavailable")
        print("Minimum temperature: unavailable")
        print("Cities monitored: None")
        return

    unique_shipments = {r["shipment_id"] for r in sensor_data}
    temperatures = [r["temperature"] for r in sensor_data]
    cities = list(dict.fromkeys(r["city"] for r in sensor_data))  # preserves order

    avg_temp = sum(temperatures) / total_records
    max_temp = max(temperatures)
    min_temp = min(temperatures)

    print(f"Total sensor records: {total_records}")
    print(f"Unique shipments: {len(unique_shipments)}")
    print(f"Average temperature: {avg_temp:.2f}")
    print(f"Maximum temperature: {max_temp}")
    print(f"Minimum temperature: {min_temp}")
    print("Cities monitored:")
    for city in cities:
        print(city)

# Sample test
sensor_data = [
    {"event_id": "EV101", "shipment_id": "SH001", "temperature": 5.2, "city": "Chennai"},
    {"event_id": "EV102", "shipment_id": "SH001", "temperature": 9.5, "city": "Chennai"},
    {"event_id": "EV103", "shipment_id": "SH002", "temperature": 4.5, "city": "Bangalore"},
    {"event_id": "EV104", "shipment_id": "SH003", "temperature": 3.0, "city": "Hyderabad"}
]
analyze_sensor_data(sensor_data)