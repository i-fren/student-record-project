# main.py

from utils import (
    clean_record,
    parse_marks,
    validate_name,
    extract_city,
    calculate_grade
)

records = [
    "101, Ali, CS, 78|82|91, city=Lahore",
    "102, Sara, SE, 88|79|85, city=Karachi",
    "103, Ahmed, CS, 90|92|89, city=Islamabad",
    "101, Ali, CS, 78|82|91, city=Lahore",
    "104, Hina, EE, 65|70|72, city= Lahore ",
    "105, , CS, 80|81|82, city=Multan",
    "106, Zoya, SE, 91|x|87, city=Karachi"
]


def process_records(records):

    students = []
    seen_ids = set()
    invalid_records = []

    dept_summary = {}
    city_count = {}

    for line in records:

        parts = clean_record(line)

        if not parts:
            invalid_records.append(line)
            continue

        sid, name, dept, marks_str, city_part = parts

        if not sid.isdigit():
            invalid_records.append(line)
            continue

        if sid in seen_ids:
            continue

        if not name or not validate_name(name):
            invalid_records.append(line)
            continue

        marks = parse_marks(marks_str)

        if not marks:
            invalid_records.append(line)
            continue

        city = extract_city(city_part)

        if not city:
            invalid_records.append(line)
            continue

        seen_ids.add(sid)

        total = sum(marks)
        avg = total / len(marks)
        grade = calculate_grade(avg)

        student = {
            "id": sid,
            "name": name,
            "dept": dept,
            "marks": marks,
            "city": city,
            "total": total,
            "average": avg,
            "grade": grade
        }

        students.append(student)

        # Department summary
        dept_summary.setdefault(dept, []).append(avg)

        # City count
        city_count[city] = city_count.get(city, 0) + 1

    return students, dept_summary, city_count, invalid_records


def analyze_students(students, dept_summary):

    # Top students
    max_avg = max(s["average"] for s in students)

    top_students = [
        s for s in students
        if s["average"] == max_avg
    ]

    # Department averages
    dept_avg = {
        dept: sum(avgs) / len(avgs)
        for dept, avgs in dept_summary.items()
    }

    return top_students, dept_avg


def sort_students(students):

    students.sort(
        key=lambda s: (
            s["dept"],
            -s["average"],
            s["name"]
        )
    )


def print_report(students, city_count):

    print("\nSTUDENT REPORT")
    print("-" * 70)

    print(
        f"{'ID':<6}"
        f"{'Name':<12}"
        f"{'Dept':<8}"
        f"{'Avg':<8}"
        f"{'Grade':<8}"
        f"{'City':<12}"
    )

    print("-" * 70)

    for s in students:

        print(
            f"{s['id']:<6}"
            f"{s['name']:<12}"
            f"{s['dept']:<8}"
            f"{s['average']:<8.2f}"
            f"{s['grade']:<8}"
            f"{s['city']:<12}"
        )

    print("\nCity Frequency:")

    for city, count in city_count.items():
        print(f"{city}: {count}")


def search_students(students):

    choice = input(
        "\nSearch by (city/dept): "
    ).strip().lower()

    value = input(
        "Enter search value: "
    ).strip()

    results = [
        s for s in students
        if s.get(choice) == value
    ]

    print("\nSearch Results:")

    for s in results:
        print(
            s["id"],
            s["name"],
            s["dept"],
            s["average"]
        )


if __name__ == "__main__":

    students, dept_summary, city_count, invalid = \
        process_records(records)

    sort_students(students)

    top_students, dept_avg = \
        analyze_students(
            students,
            dept_summary
        )

    print_report(
        students,
        city_count
    )

    search_students(students)