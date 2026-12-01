# === Stage 74: Add a snapshot comparison helper for before/after states ===
# Project: PetCareLog
def compare_snapshots(before, after, fields):
    before = before or {}
    after = after or {}
    diff = {}
    for field in fields:
        old = before.get(field)
        new = after.get(field)
        if old != new:
            diff[field] = {"before": old, "after": new}
    return diff


def summarize_change(before, after, fields):
    diff = compare_snapshots(before, after, fields)
    summary = []
    for field, change in diff.items():
        old = change["before"]
        new = change["after"]
        delta = new - old if isinstance(new, (int, float)) and isinstance(old, (int, float)) else None
        if delta is not None:
            direction = "up" if delta > 0 else "down"
            summary.append(f"{field}: {direction} by {abs(delta)} ({old} -> {new})")
        else:
            summary.append(f"{field}: {old} -> {new}")
    return summary


def format_comparison(before, after, fields):
    summary = summarize_change(before, after, fields)
    if not summary:
        return "No changes detected."
    lines = ["Snapshot comparison:"]
    for line in summary:
        lines.append(f"  - {line}")
    return "\n".join(lines)
