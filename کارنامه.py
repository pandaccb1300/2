def is_valid_name(text):
    letters = text.replace(" ", "")
    return letters.isalpha()


def read_score(prompt):
    while True:
        text = input(prompt).strip()
        if text.isdecimal() and int(text) <= 20:
            return int(text)
        print("Enter a number from 0 to 20!")


def grade(average):
    if average >= 17:
        return "A"
    elif average >= 14:
        return "B"
    elif average >= 10:
        return "C"
    else:
        return "F"


def print_report(report):
    if len(report) == 0:
        print("No students were recorded.")
        return

    total = 0
    passed = 0
    count_a = 0
    count_b = 0
    count_c = 0
    count_f = 0
    best_name = ""
    best_average = -1

    print("----- Report Card -----")
    for student in report:
        name = student[0]
        average = student[1]
        letter = student[2]
        total = total + student[3]

        print(name, "- Average:", average, "- Grade:", letter)

        if average >= 10:
            passed = passed + 1

        if letter == "A":
            count_a = count_a + 1
        elif letter == "B":
            count_b = count_b + 1
        elif letter == "C":
            count_c = count_c + 1
        else:
            count_f = count_f + 1

        if average > best_average:
            best_average = average
            best_name = name

    class_average = total / (len(report) * 3)

    print("----- Statistics -----")
    print("Number of students:", len(report))
    print("Class average:", round(class_average, 2))
    print("Best student:", best_name, "-", best_average)
    print("Passed:", passed)
    print("A:", count_a, " B:", count_b, " C:", count_c, " F:", count_f)


def main():
    report = []

    while True:
        name = input("Student name: ").strip()

        if name.lower() == "end":
            break

        if not is_valid_name(name):
            print("Name must have only letters and spaces!")
            continue

        name = name.title()
        s1 = read_score("Score 1 (0-20): ")
        s2 = read_score("Score 2 (0-20): ")
        s3 = read_score("Score 3 (0-20): ")

        average = round((s1 + s2 + s3) / 3, 2)
        report.append([name, average, grade(average), s1 + s2 + s3])

    print_report(report)


main()

