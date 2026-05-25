# utils.py

def clean_record(line):
    """Remove extra spaces and validate structure"""
    if not line or "," not in line:
        return None

    parts = [p.strip() for p in line.split(",")]

    if len(parts) < 5:
        return None

    return parts


def parse_marks(marks_str):
    """Convert marks string into list of integers"""
    marks = []

    for m in marks_str.split("|"):
        m = m.strip()

        if not m.isdigit():
            return None

        marks.append(int(m))

    return marks


def validate_name(name):
    """Check name contains alphabetic characters only"""
    return name.replace(" ", "").isalpha()


def extract_city(city_part):
    """Extract city from key=value format"""
    if "=" not in city_part:
        return None

    key, value = city_part.split("=")

    if key.strip() != "city":
        return None

    return value.strip()


def calculate_grade(avg):
    """Return grade based on average"""
    if avg >= 85:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    else:
        return "D"