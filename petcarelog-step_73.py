# === Stage 73: Add a lightweight HTML report export ===
# Project: PetCareLog
def export_html_report(log, filename="petcare_report.html"):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("<!DOCTYPE html><html><head><meta charset='utf-8'><title>PetCareLog</title></head><body>")
        f.write(f"<h1>PetCareLog Report</h1>")
        for pet in log.pets:
            f.write(f"<h2>{pet.name}</h2>")
            f.write(f"<p>Species: {pet.species} | Weight: {pet.weight} kg</p>")
            f.write("<h3>Feeding Schedule</h3><ul>")
            for feeding in pet.feedings:
                f.write(f"<li>{feeding.time} - {feeding.amount}g</li>")
            f.write("</ul>")
            f.write("<h3>Vet Visits</h3><ul>")
            for visit in pet.vet_visits:
                f.write(f"<li>{visit.date} - {visit.reason}</li>")
            f.write("</ul>")
            f.write("<h3>Medications</h3><ul>")
            for med in pet.medications:
                f.write(f"<li>{med.name} - {med.dosage}</li>")
            f.write("</ul>")
            f.write("<h3>Weight History</h3><ul>")
            for entry in pet.weights:
                f.write(f"<li>{entry.date} - {entry.weight} kg</li>")
            f.write("</ul>")
        f.write("</body></html>")
