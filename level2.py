def validate_record(record):
    for field, label in [
        ("event_id", "Missing event ID"),
        ("shipment_id", "Missing shipment ID"),
        ("sensor_id", "Missing sensor ID"),
    ]:
        val = record.get(field)
        if not val or not str(val).strip():
            return False, label

    try:
        temp = float(record.get("temperature"))
    except (TypeError, ValueError):
        return False, "Invalid temperature"

    if not (-50 <= temp <= 60):
        return False, "Temperature outside sensor range"

    try:
        battery_raw = record.get("battery")
        battery = int(battery_raw)
        if str(battery) != str(battery_raw).strip() and not isinstance(battery_raw, int):
            raise ValueError
    except (TypeError, ValueError):
        return False, "Invalid battery percentage"

    if not (0 <= battery <= 100):
        return False, "Invalid battery percentage"

    cleaned = dict(record)
    cleaned["temperature"] = temp
    cleaned["battery"] = battery
    return True, cleaned


def separate_valid_invalid(records):
    valid, invalid = [], []
    for record in records:
        is_valid, result = validate_record(record)
        if is_valid:
            valid.append(result)
        else:
            invalid.append((record, result))
    return valid, invalid

# Sample test
raw_data = [
    {"event_id": "EV201", "shipment_id": "SH001", "sensor_id": "SN01", "temperature": "5.5", "battery": "90"},
    {"event_id": "EV202", "shipment_id": "SH001", "sensor_id": "SN01", "temperature": "invalid", "battery": "85"},
    {"event_id": "EV203", "shipment_id": "", "sensor_id": "SN02", "temperature": "4.5", "battery": "80"},
    {"event_id": "EV204", "shipment_id": "SH002", "sensor_id": "SN03", "temperature": "65", "battery": "70"},
    {"event_id": "EV205", "shipment_id": "SH002", "sensor_id": "SN03", "temperature": "6.5", "battery": "150"},
]

valid, invalid = separate_valid_invalid(raw_data)
print(f"Total records: {len(raw_data)}")
print(f"Valid records: {len(valid)}")
print(f"Invalid records: {len(invalid)}")
print("\nValid event IDs:")
for r in valid:
    print(r["event_id"])
print("\nInvalid records:")
for r, reason in invalid:
    print(f"{r.get('event_id', 'UNKNOWN')} - {reason}")