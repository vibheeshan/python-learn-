def grade_for(average):
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 50:
        return "C"
    return "F"


def average(marks):
    return sum(marks) / len(marks)


students = {
    "Asha": [88, 92, 79],
    "Ravi": [65, 58, 71],
    "Meena": [95, 91, 98],
}

print(f"{'Name':<8}{'Average':>8}{'Grade':>7}")
for name, marks in students.items():
    avg = average(marks)
    print(f"{name:<8}{avg:>8.2f}{grade_for(avg):>7}")