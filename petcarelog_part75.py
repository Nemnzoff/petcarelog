# === Stage 75: Add a validation report that lists warnings and errors ===
# Project: PetCareLog
def generate_validation_report(entries, medications, weight_records):
    warnings = []
    errors = []

    for e in entries:
        if not e.get("pet_id"):
            warnings.append(f"Entry {e.get('id')}: missing pet_id.")
        if not e.get("timestamp"):
            warnings.append(f"Entry {e.get('id')}: missing timestamp.")
        if e.get("amount") is not None and not isinstance(e["amount"], (int, float)):
            errors.append(f"Entry {e.get('id')}: amount is not numeric.")

    for m in medications:
        if not m.get("dosage") or m["dosage"] <= 0:
            warnings.append(f"Medication {m.get('id')}: invalid dosage.")
        if not m.get("frequency"):
            warnings.append(f"Medication {m.get('id')}: missing frequency.")

    for w in weight_records:
        if w.get("weight") is not None and w["weight"] <= 0:
            warnings.append(f"Weight record {w.get('id')}: non-positive weight.")

    report = {
        "warnings": warnings,
        "errors": errors,
        "error_count": len(errors),
        "warning_count": len(warnings),
    }
    return report
