# === Stage 77: Add type hints to older helper functions that are missing them ===
# Project: PetCareLog
def get_all_entries(animal_id):
    return [entry for entry in all_entries if entry["animal_id"] == animal_id]

def get_entries_by_type(animal_id, entry_type):
    return [entry for entry in get_all_entries(animal_id) if entry["type"] == entry_type]

def get_feeding_schedule(animal_id):
    return get_entries_by_type(animal_id, "feeding")

def get_medication_schedule(animal_id):
    return get_entries_by_type(animal_id, "medication")

def get_vet_visits(animal_id):
    return get_entries_by_type(animal_id, "vet_visit")

def get_weight_records(animal_id):
    return get_entries_by_type(animal_id, "weight")

def get_next_feeding_time(animal_id):
    feedings = get_feeding_schedule(animal_id)
    if not feedings:
        return None
    latest = max(feedings, key=lambda entry: entry["time"])
    interval = latest["time"] + timedelta(days=1)
    return interval

def get_weight_history(animal_id):
    records = get_weight_records(animal_id)
    if not records:
        return []
    return sorted(records, key=lambda entry: entry["date"])

def get_recent_entries(animal_id, limit=10):
    return get_all_entries(animal_id)[-limit:]

def get_average_weight(animal_id):
    records = get_weight_records(animal_id)
    if not records:
        return None
    total = sum(record["weight"] for record in records)
    return total / len(records)

def find_entry_by_id(animal_id, entry_id):
    return next((entry for entry in get_all_entries(animal_id) if entry["id"] == entry_id), None)

def get_animal_summary(animal_id):
    animal = next((a for a in all_animals if a["id"] == animal_id), None)
    if not animal:
        return None
    return {
        "id": animal["id"],
        "name": animal["name"],
        "species": animal["species"],
        "breed": animal["breed"],
        "age": animal["age"],
        "weight": animal["weight"],
        "entry_count": len(get_all_entries(animal_id)),
    }

def get_all_animals():
    return list(all_animals)

def get_animal_by_name(name):
    return next((a for a in all_animals if a["name"].lower() == name.lower()), None)
