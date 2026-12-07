# === Stage 81: Add final README text as a module string with usage examples ===
# Project: PetCareLog
USAGE_TEXT = """
PetCareLog - Household Pet Care Log
===================================

Track feeding schedules, vet visits, medications, and weight for your pets.

Basic usage
-----------
>>> from petcarelog import PetCareLog
>>> log = PetCareLog()
>>> log.add_pet("Buddy", species="dog", age=3)
>>> log.add_feeding("Buddy", "Morning", amount=150, unit="g", note="Kibble")
>>> log.add_weight("Buddy", 24.5, date="2025-01-10")
>>> log.add_medication("Buddy", name="Antibiotics", dosage="1 tablet",
...                     frequency="daily", start="2025-01-05", end="2025-01-12")
>>> log.add_vet_visit("Buddy", date="2025-01-08", clinic="City Vet",
...                    reason="Annual checkup", cost=60.0)

Retrieving data
---------------
>>> log.list_pets()
>>> log.get_feeding_schedule("Buddy")
>>> log.get_weight_history("Buddy")
>>> log.get_medication_schedule("Buddy")
>>> log.get_vet_visits("Buddy")

Weight tracking
---------------
>>> log.add_weight("Buddy", 24.7, date="2025-01-17")
>>> log.get_weight_trend("Buddy")

Reporting
---------
>>> log.generate_summary("Buddy")
>>> log.generate_monthly_report("Buddy", month="2025-01")

Persistence
-----------
>>> log.save("buddy.json")
>>> log.load("buddy.json")

All functions are dependency-free and keep every addition self-contained.
"""
