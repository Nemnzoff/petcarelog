# === Stage 82: Add an end-to-end demo function that prints a complete walkthrough ===
# Project: PetCareLog
def demo_pet_care_log():
    pets = {
        "Bella": {"species": "Dog", "weight": 22.5, "last_vet": "2024-01-15"},
        "Whiskers": {"species": "Cat", "weight": 4.2, "last_vet": "2024-02-03"},
    }
    for name, info in pets.items():
        print(f"PET: {name} ({info['species']})")
        print(f"  Weight: {info['weight']} kg")
        print(f"  Last vet visit: {info['last_vet']}")
        print("  Feeding schedule:")
        for time, amount in [("08:00", "1/2 cup"), ("18:00", "1/2 cup")]:
            print(f"    {time}: {amount}")
        print("  Medications:")
        for med, note in [("Heartgard", "Every 3 months"), ("Flea treatment", "Monthly")]:
            print(f"    {med}: {note}")
        print()
    print("Demo complete. All records logged successfully.")

if __name__ == "__main__":
    demo_pet_care_log()
