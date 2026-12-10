"""Part 1 Task A: complete the two algorithm functions; presentation is supplied."""

from Final_Part_1.assessment_data import SCANS
from Final_Part_1.show_results import show_duplicates


def duplicate_badges_scan(records):
    """Return each repeated badge ID once, in first-repeat order."""
    # TODO: Implement the direct-comparison reporting contract.
    duplicates = []
    for i, record in enumerate(records):
        for j in range(i):
            if records[j]["badge_id"] == record["badge_id"] and record["badge_id"] not in duplicates:
                duplicates.append(record["badge_id"])
                break
    return duplicates

def duplicate_badges_set(records):
    """Return the same ordered duplicate report using set membership."""
    # TODO: Implement the set-supported reporting contract.
    duplicates = []
    seen = set()
    reported = set()
    for record in records:
        if record["badge_id"] in seen:
            if record["badge_id"] not in reported:
                duplicates.append(record["badge_id"])
                reported.add(record["badge_id"])
        else:
            seen.add(record["badge_id"])
    return duplicates



def main():
    """Show the same useful duplicate report from both approaches."""
    show_duplicates("BADGE SCAN REVIEW - DIRECT COMPARISON", duplicate_badges_scan(SCANS))
    show_duplicates("\nBADGE SCAN REVIEW - SET-SUPPORTED", duplicate_badges_set(SCANS))
    print("An ID is reported once, when its first repeat is encountered.")
    print("Badge ID defines identity; the person's name does not.")


if __name__ == "__main__":
    main()
