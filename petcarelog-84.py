# === Stage 84: Add final cleanup for unused helpers and duplicate code ===
# Project: PetCareLog
def prune_feed_schedule(schedule, days=7):
    """Remove outdated entries from a feeding schedule list."""
    return [entry for entry in schedule if entry.get("days_until", 0) <= days]

def dedupe_weight_records(records):
    """Keep the latest weight reading per pet."""
    latest = {}
    for record in records:
        if record["pet_id"] not in latest or record["date"] > latest[record["pet_id"]]["date"]:
            latest[record["pet_id"]] = record
    return list(latest.values())

def normalize_entry(entry):
    """Standardize entry keys for consistent storage."""
    return {
        "id": entry.get("id"),
        "pet_id": entry.get("pet_id"),
        "date": entry.get("date"),
        "notes": entry.get("notes", ""),
    }

def merge_vet_records(existing, new_records):
    """Append new vet records without duplicating by visit id."""
    merged = list(existing)
    for record in new_records:
        if not any(v["id"] == record["id"] for v in merged):
            merged.append(record)
    return merged
