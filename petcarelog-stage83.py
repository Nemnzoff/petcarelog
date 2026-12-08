# === Stage 83: Add regression tests for the final demo workflow ===
# Project: PetCareLog
def test_demo_workflow_end_to_end():
    pet = Pet("Buddy", "Dog")
    pet.add_feeding("Kibble", 60)
    pet.add_feeding("Water", 200)
    pet.add_vet_visit("Annual checkup", "Dr. Smith", "2024-05-01", 45.0)
    pet.add_medication("Heartworm", "Daily", "2024-05-05", 12.5)
    pet.add_weight(28.5)
    assert len(pet.feedings) == 2
    assert len(pet.vet_visits) == 1
    assert len(pet.medications) == 1
    assert len(pet.weights) == 1
    assert pet.weights[-1] == 28.5
    total_food = sum(f["grams"] for f in pet.feedings)
    assert total_food == 80
    assert pet.vet_visits[-1]["cost"] == 45.0
    assert pet.medications[-1]["dosage"] == "Daily"
    assert pet.medications[-1]["start_date"] == "2024-05-05"
    report = pet.generate_report()
    assert "Buddy" in report
    assert "Feeding" in report
    assert "Vet Visit" in report
    assert "Medication" in report
    assert "Weight" in report
    assert "Total food" in report
