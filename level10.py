import json
from collections import defaultdict

def run_polarchain_etl(raw_sensor_data, shipment_metadata, processed_ids=None):
    seen_ids = set(processed_ids) if processed_ids else set()
    valid_records = []
    invalid_records = []
    duplicate_records = []

    # 1-4: Validate, convert types, and deduplicate
    for record in raw_sensor_data:
        event_id = record.get("event_id")
        shipment_id = record.get("shipment_id")
        if not event_id or not str(event_id).strip():
            invalid_records.append((record, "Missing event ID"))
            continue
        if not shipment_id or not str(shipment_id).strip():
            invalid_records.append((record, "Missing shipment ID"))
            continue

        try:
            temp = float(record.get("temperature"))
            if not (-50 <= temp <= 60):
                raise ValueError
        except (TypeError, ValueError):
            invalid_records.append((record, "Invalid temperature"))
            continue

        try:
            battery = int(record.get("battery"))
            if not (0 <= battery <= 100):
                raise ValueError
        except (TypeError, ValueError):
            invalid_records.append((record, "Invalid battery percentage"))
            continue

        if event_id in seen_ids:
            duplicate_records.append(record)
            continue

        seen_ids.add(event_id)

        # 5: Classify temperature
        if temp < 2.0:
            status = "FREEZING"
            alert = "Critical: Temperature below safe range"
        elif temp <= 8.0:
            status = "SAFE"
            alert = "Temperature normal"
        else:
            status = "WARM"
            alert = "Warning: Temperature above safe range"

        valid_records.append({
            **record,
            "temperature": temp,
            "battery": battery,
            "temperature_status": status,
            "alert_message": alert,
        })

    # 6: Group by shipment
    grouped = defaultdict(list)
    for r in valid_records:
        grouped[r["shipment_id"]].append(r)

    # 7-9: Enrich, calculate risk, and identify attention shipments
    meta_lookup = {m["shipment_id"]: m for m in shipment_metadata}
    shipment_reports = {}
    attention_shipments = []

    for sid, recs in grouped.items():
        temps = [r["temperature"] for r in recs]
        min_battery = min(r["battery"] for r in recs)
        safe_count = sum(1 for r in recs if r["temperature_status"] == "SAFE")
        unsafe_count = len(recs) - safe_count
        avg_temp = round(sum(temps) / len(temps), 2)
        min_temp = min(temps)
        max_temp = max(temps)

        meta = meta_lookup.get(sid, {})
        priority = meta.get("priority", "Normal")

        # Risk scoring (Level 7 rules)
        score = 0
        if avg_temp > 8.0:
            score += 40
        if min_temp < 2.0:
            score += 40
        if unsafe_count > 2:
            score += 20
        if min_battery < 20:
            score += 20
        if priority == "Critical":
            score += 10

        if score >= 80:
            risk = "CRITICAL"
        elif score >= 50:
            risk = "HIGH"
        elif score >= 20:
            risk = "MEDIUM"
        else:
            risk = "LOW"

        if risk in ("HIGH", "CRITICAL") or unsafe_count > 0:
            attention_shipments.append(sid)

        shipment_reports[sid] = {
            "vehicle": meta.get("vehicle", "UNKNOWN"),
            "destination": meta.get("destination", "UNKNOWN"),
            "priority": priority,
            "avg_temp": avg_temp,
            "min_temp": min_temp,
            "max_temp": max_temp,
            "safe_readings": safe_count,
            "unsafe_readings": unsafe_count,
            "min_battery": min_battery,
            "risk_score": score,
            "risk_category": risk,
        }

    # 10: Build final JSON report
    final_report = {
        "quality_summary": {
            "raw_records_received": len(raw_sensor_data),
            "invalid_records": len(invalid_records),
            "duplicate_records": len(duplicate_records),
            "valid_unique_records": len(valid_records),
        },
        "total_shipments": len(shipment_reports),
        "shipments_requiring_attention": attention_shipments,
        "shipments": shipment_reports,
    }
    return final_report

# Sample run
raw_sensor_data = [
    {"event_id": "EV1001", "shipment_id": "SH001", "temperature": "5.0", "battery": "90", "city": "Chennai"},
    {"event_id": "EV1002", "shipment_id": "SH001", "temperature": "10.0", "battery": "85", "city": "Chennai"},
    {"event_id": "EV1003", "shipment_id": "SH002", "temperature": "4.0", "battery": "80", "city": "Bangalore"},
    {"event_id": "EV1004", "shipment_id": "SH002", "temperature": "1.0", "battery": "80", "city": "Bangalore"},
    {"event_id": "EV1004", "shipment_id": "SH002", "temperature": "1.0", "battery": "80", "city": "Bangalore"},
    {"event_id": "EV1005", "shipment_id": "SH003", "temperature": "invalid", "battery": "70", "city": "Hyderabad"},
    {"event_id": "EV1006", "shipment_id": "SH003", "temperature": "5.0", "battery": "15", "city": "Hyderabad"},
]

shipment_metadata = [
    {"shipment_id": "SH001", "vehicle": "V101", "priority": "Critical", "destination": "Bangalore"},
    {"shipment_id": "SH002", "vehicle": "V102", "priority": "Normal", "destination": "Chennai"},
    {"shipment_id": "SH003", "vehicle": "V103", "priority": "Critical", "destination": "Coimbatore"},
]

report = run_polarchain_etl(raw_sensor_data, shipment_metadata)
print(json.dumps(report, indent=2))