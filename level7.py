def calculate_risk_score(shipment):
    score = 0
    if shipment.get("avg_temp", 0) > 8.0:
        score += 40
    if shipment.get("min_temp", 0) < 2.0:
        score += 40
    if shipment.get("unsafe_count", 0) > 2:
        score += 20
    if shipment.get("battery", 100) < 20:
        score += 20
    if shipment.get("priority") == "Critical":
        score += 10
    return score

def classify_risk(score):
    if score >= 80:
        return "CRITICAL"
    elif score >= 50:
        return "HIGH"
    elif score >= 20:
        return "MEDIUM"
    return "LOW"

# Sample test
shipments = [
    {"shipment_id": "SH001", "avg_temp": 9.5, "min_temp": 5.0, "unsafe_count": 3, "battery": 15, "priority": "Critical"},
    {"shipment_id": "SH002", "avg_temp": 5.0, "min_temp": 4.0, "unsafe_count": 0, "battery": 90, "priority": "Normal"},
    {"shipment_id": "SH003", "avg_temp": 5.0, "min_temp": 1.0, "unsafe_count": 1, "battery": 90, "priority": "Normal"},
]

for s in shipments:
    score = calculate_risk_score(s)
    print(f"{s['shipment_id']} -> Score: {score}, Risk: {classify_risk(score)}")