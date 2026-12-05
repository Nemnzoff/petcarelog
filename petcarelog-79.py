# === Stage 79: Add a final self-check command that runs validations and demo operations ===
# Project: PetCareLog
def run_self_check():
    data = load_data()
    pets = list(data["pets"].values())
    assert len(pets) >= 1, "no pets recorded"
    for pet in pets:
        assert pet["name"], "pet name missing"
        assert pet["weight"] > 0, "weight must be positive"
        assert "feedings" in pet, "pet missing feedings"
    logs = list(data["logs"].values())
    assert len(logs) >= 1, "no logs recorded"
    for log in logs:
        assert log["timestamp"], "log timestamp missing"
        assert log["type"] in {"feeding", "vet", "medication"}, "unknown log type"
    print("validation passed:", len(pets), "pets,", len(logs), "logs")
    for pet in pets:
        last = max(pet["weight_history"], key=lambda w: w["timestamp"])
        print("last weight for", pet["name"], "is", last["weight"], "kg")
    demo = new_pet(name="Rex", species="dog", weight=25.0)
    data["pets"][demo["id"]] = demo
    demo["weight_history"] = [
        {"timestamp": "2026-01-01T00:00:00", "weight": 24.0},
        {"timestamp": "2026-01-02T00:00:00", "weight": 25.0},
    ]
    demo["feedings"] = [
        {"timestamp": "2026-01-02T08:00:00", "amount": 100, "unit": "g"},
    ]
    data["logs"][demo["id"]] = demo["feedings"]
    demo_log = new_log(pet_id=demo["id"], type="vet", note="checkup", timestamp="2026-01-02T10:00:00")
    data["logs"][demo_log["id"]] = demo_log
    save_data(data)
    print("demo operations written to file")
