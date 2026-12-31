def process_incremental_batch(batch, processed_ids):
    updated_ids = set(processed_ids)
    new_records = []
    already_processed = []

    for record in batch:
        event_id = record["event_id"]
        if event_id in updated_ids:
            already_processed.append(record)
        else:
            updated_ids.add(event_id)
            new_records.append(record)

    return new_records, already_processed, updated_ids

# Sample test
processed_ids = {"EV801", "EV802", "EV803"}
new_batch = [
    {"event_id": "EV802", "temperature": 5.0},
    {"event_id": "EV804", "temperature": 6.0},
    {"event_id": "EV805", "temperature": 9.0},
    {"event_id": "EV803", "temperature": 4.0},
    {"event_id": "EV806", "temperature": 3.0},
]

new_recs, old_recs, updated = process_incremental_batch(new_batch, processed_ids)
print(f"Previously processed events: {len(old_recs)}")
print(f"New events: {len(new_recs)}")
print("New event IDs:")
for r in new_recs:
    print(r["event_id"])
print(f"Updated processed count: {len(updated)}")