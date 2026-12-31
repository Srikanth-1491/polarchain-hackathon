def enrich_shipments(sensor_summary, shipment_info):
    lookup = {item["shipment_id"]: item for item in shipment_info}
    enriched = []

    for record in sensor_summary:
        sid = record["shipment_id"]
        meta = lookup.get(sid, {})
        enriched.append({
            **record,
            "vehicle": meta.get("vehicle", "UNKNOWN"),
            "destination": meta.get("destination", "UNKNOWN"),
        })
    return enriched

# Sample test
sensor_summary = [
    {"shipment_id": "SH001", "average_temp": 7.2},
    {"shipment_id": "SH002", "average_temp": 4.0},
    {"shipment_id": "SH003", "average_temp": 9.5},
    {"shipment_id": "SH004", "average_temp": 5.5},
]
shipment_info = [
    {"shipment_id": "SH001", "vehicle": "V101", "destination": "Bangalore"},
    {"shipment_id": "SH002", "vehicle": "V102", "destination": "Coimbatore"},
    {"shipment_id": "SH003", "vehicle": "V103", "destination": "Hyderabad"},
]

for item in enrich_shipments(sensor_summary, shipment_info):
    print(f"{item['shipment_id']} | {item['vehicle']} | {item['destination']} | {item['average_temp']}")