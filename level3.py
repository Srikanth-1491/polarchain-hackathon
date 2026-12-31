def remove_duplicates(records):
    seen_ids = set()
    unique_records = []
    duplicate_records = []

    for record in records:
        event_id = record["event_id"]
        if event_id in seen_ids:
            duplicate_records.append(record)
        else:
            seen_ids.add(event_id)
            unique_records.append(record)

    return unique_records, duplicate_records

# Sample test
records = [
    {"event_id": "EV301", "temperature": 5.0},
    {"event_id": "EV302", "temperature": 7.0},
    {"event_id": "EV301", "temperature": 5.0},
    {"event_id": "EV303", "temperature": 4.0},
    {"event_id": "EV302", "temperature": 7.0},
    {"event_id": "EV304", "temperature": 5.0},
]

unique, dupes = remove_duplicates(records)
print(f"Total records: {len(records)}")
print(f"Unique records: {len(unique)}")
print(f"Duplicate records: {len(dupes)}")
print("\nUnique events:")
for r in unique:
    print(r["event_id"])
print("\nDuplicate events:")
for r in dupes:
    print(r["event_id"])