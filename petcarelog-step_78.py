# === Stage 78: Refactor one large function into smaller helpers while preserving behavior ===
# Project: PetCareLog
def format_date(date):
    return date.strftime("%Y-%m-%d") if date else "N/A"


def calculate_average_weight(records):
    weights = [record["weight"] for record in records if record.get("weight")]
    return sum(weights) / len(weights) if weights else 0.0


def get_medication_by_name(medications, name):
    for medication in medications:
        if medication["name"].lower() == name.lower():
            return medication
    return None


def get_vet_visits_in_range(visits, start_date, end_date):
    return [
        visit
        for visit in visits
        if start_date
        <= visit["date"]
        <= end_date
        and format_date(visit["date"])
        in (format_date(start_date), format_date(end_date))
    ]


def get_weight_records_in_range(records, start_date, end_date):
    return [
        record
        for record in records
        if record.get("weight")
        and start_date <= record["date"] <= end_date
        and format_date(record["date"])
        in (format_date(start_date), format_date(end_date))
    ]
