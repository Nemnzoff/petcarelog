# === Stage 80: Polish user-facing messages, names, and examples for consistency ===
# Project: PetCareLog
# Step 80: consistent, human-friendly labels, messages, and examples for PetCareLog

EVENT_LABELS = {
    "FEEDING": "Feeding",
    "VET_VISIT": "Vet visit",
    "MEDICATION": "Medication",
    "WEIGHT": "Weight check",
    "VACCINATION": "Vaccination",
    "GROOMING": "Grooming",
    "PLAY": "Playtime",
}

GREETING = (
    "Welcome to PetCareLog! "
    "Track feedings, vet visits, medications, and weight in one place."
)

HELP_TEXT = (
    "Commands:\n"
    "  add feeding   - log a feeding\n"
    "  add vet       - log a vet visit\n"
    "  add med       - log a medication\n"
    "  add weight    - log a weight reading\n"
    "  list          - show all entries\n"
    "  stats         - show summary statistics\n"
    "  help          - show this help\n"
    "  quit          - exit the program"
)

EXAMPLES = (
    "  add feeding   'Morning kibble for Biscuit'\n"
    "  add weight    'Biscuit 4.2 kg'\n"
    "  add med       'Amoxicillin 1 tablet for 7 days'\n"
    "  add vet       'Annual checkup at Maple Vet'\n"
    "  list\n"
    "  stats\n"
    "  help"
)

CONFIRMATION = "Entry saved."
NOT_FOUND = "No entries found yet."
INVALID = "That command is not recognized."
GOODBYE = "Goodbye! Take care of your pets."
