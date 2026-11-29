# === Stage 72: Add Markdown report export ===
# Project: PetCareLog
def export_markdown(logs, pets):
    lines = ["# PetCareLog Report", ""]
    total_feeds = 0
    total_med_doses = 0
    for pet in pets:
        entries = [e for e in logs if e['pet'] == pet['name']]
        feeds = [e for e in entries if e['type'] == 'feed']
        meds = [e for e in entries if e['type'] == 'medication']
        vet = [e for e in entries if e['type'] == 'vet']
        total_feeds += len(feeds)
        total_med_doses += sum(e.get('doses', 0) for e in meds)
        lines.append(f"## {pet['name']}")
        lines.append("")
        lines.append(f"Total Feeds: {len(feeds)}")
        lines.append(f"Total Medication Doses: {total_med_doses}")
        lines.append(f"Vet Visits: {len(vet)}")
        lines.append("")
        if pet.get('weights'):
            lines.append("Weight History:")
            for w in pet['weights']:
                lines.append(f"  - {w['date']}: {w['weight']} kg")
            lines.append("")
        if entries:
            lines.append("Recent Entries:")
            for e in entries[-5:]:
                lines.append(f"  - {e['date']} | {e['type']} | {e['note']}")
            lines.append("")
    report = "\n".join(lines)
    with open("pet_care_report.md", "w", encoding="utf-8") as f:
        f.write(report)
    return report
