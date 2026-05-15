import re

def extract_fields(text):
    def find(pattern):
        m = re.search(pattern, text, re.I)
        return m.group(1).strip() if m else None

    return {
        "policy_number": find(r"Policy[:\- ]*(\w+)"),
        "policyholder_name": find(r"Holder[:\- ]*([A-Za-z ]+)"),
        "incident_date": find(r"Date[:\- ]*([\d/]+)"),
        "location": find(r"Location[:\- ]*([A-Za-z0-9 ,]+)"),
        "description": text,
        "estimated_damage": find(r"Estimate[:\- ]*(\d+)")
    }