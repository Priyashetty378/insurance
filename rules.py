def route_claim(data):

    desc = data.get("description","").lower()

    if any(x in desc for x in ["fraud","staged","inconsistent"]):
        return "Investigation Flag", "Fraud detected"

    mandatory = ["policy_number","policyholder_name","incident_date","location"]
    missing = [m for m in mandatory if not data.get(m)]

    if missing:
        return "Manual Review", f"Missing fields: {missing}"

    damage = float(data.get("estimated_damage") or 0)

    if damage < 25000:
        return "Fast-track", "Low damage"

    return "Manual Review", "High value claim"