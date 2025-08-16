#!/usr/bin/python3
# -*- coding: utf-8 -*-
# ALU Student Grade Processing Script

from typing import List, Dict, Tuple


def prompting() -> List[Dict]:
    """Prompt user for assignments, grades, weights, 
    making the directories for easier calculations and grouping"""
    assignments = []
    while True:
        name = input("Enter the assignment name: ")
        category = input("Enter the category (Formative or Summative): ").capitalize()
        while category not in ["Formative", "Summative"]:
            print("Invalid category. Please enter 'Formative' or 'Summative'.")
            category = input("Enter the category (Formative or Summative): ").capitalize()

        try:
            weight = float(input("Enter the weight of the assignment (e.g., 20 or 30): "))
        except ValueError:
            print("Invalid weight. Please enter a numeric value.")
            continue

        grade_input = input("Enter the grade obtained (marks/total): ")
        try:
            marks_str, total_str = grade_input.split('/')
            marks = float(marks_str)
            total = float(total_str)
        except ValueError:
            print("Invalid grade format. Please use 'marks/total', " \
            "Re-enter your assignment well and carefully.")
            continue

        if total <= 0:
            print("Total must be greater than zero, check marks again.")
            continue

        percentage = (marks / total) * 100
        if not (0 <= percentage <= 100):
            print("Percentage must be between 0 and 100," \
            "Re-enter your assignment data.")
            continue

        assignments.append({
            "name": name,
            "category": category.lower(),
            "weight": weight,
            "grade(%)": percentage
        })

        any_other_assignment = input("Do you have other assignments to enter? (yes/no): ").lower().strip()
        if any_other_assignment in ["no", "n"]:
            break
        elif any_other_assignment not in ["yes", "y"]:
            print("Invalid input. Please use 'yes' or 'no'. Continuing...")

    return assignments

def categorization(assignments: List[Dict]) -> Tuple[float, float, float, float, float, float, float]:
    """Categorize assignments and calculate weighted grades and averages."""
    #calculating summation of every category
    formative = [a for a in assignments if a["category"] == "formative"]
    summative = [a for a in assignments if a["category"] == "summative"]

    formative_total = sum(a["weight"] * a["grade(%)"] / 100 for a in formative)
    summative_total = sum(a["weight"] * a["grade(%)"] / 100 for a in summative)
    total_grade = formative_total + summative_total

    #calculating total weight
    total_weight = sum(a["weight"] for a in assignments)
    if not assignments:
        print("No assignments entered.\
              Re-run the file then enter the assignments, please!!")
        return 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0

    assignments_avg = total_grade / len(assignments)
    formative_avg = formative_total / len(formative) if formative else 0.0
    summative_avg = summative_total / len(summative) if summative else 0.0

    print("\nCategorizing assignments:")
    print("=" * 65)
    print(f"Formative Total:    {formative_total:.2f}")
    print(f"Summative Total:    {summative_total:.2f}")
    print(f"Overall Total Grade:      {total_grade:.2f}")
    print(f"Average Assignment Grade:   {assignments_avg:.2f}")
    print(f"Total weight assignments:   {total_weight:.2f}")
    print("=" * 65)

    return formative_total, summative_total, total_grade, assignments_avg, formative_avg, summative_avg, total_weight



def display_results(assignments: List[Dict],
                    formative_total: float,
                    summative_total: float,
                    total_grade: float,
                    assignments_avg: float,
                    formative_avg: float,
                    summative_avg: float,
                    total_weight: float):
    """display of the transcript, including calculation of gpa and also display of pass/fail decision"""
    #table format, separators and headers and what to be in it 
    headers = ["Assignment Name", "Category", "Grade (%)", "Weight", "Grade"]
    col_widths = [20, 12, 12, 8, 16]

    def print_row(row_data):
        print(" | ".join(str(data).ljust(width) for data, width in zip(row_data, col_widths)))

    def print_separator():
        print("-" * (sum(col_widths) + 3 * (len(col_widths) - 1)))

    print("\nFinal Results:")
    print_separator()
    print_row(headers)
    print_separator()

    for a in assignments:
        grade = a["weight"] * a["grade(%)"] / 100
        row = [
            a["name"],
            a["category"].capitalize(),
            f"{a['grade(%)']:.2f}",
            f"{a['weight']:.0f}",
            f"{grade:.2f}"
        ]
        print_row(row)

    print_separator()
    print_row(["Formative Total", "", "", "", f"{formative_total:.2f}"])
    print_row(["Summative Total", "", "", "", f"{summative_total:.2f}"])
    #GPA calculation 
    gpa = (total_grade / total_weight) * 5
    print_row(["GPA (out of 5)", "", "", "", f"{gpa:.2f}"])
    print_separator()

    # pass/fail decision making
    print("\nPass/Fail Decision:")
    passed_formative = formative_total >= formative_avg
    passed_summative = summative_total >= summative_avg

    if passed_formative and passed_summative:
        print("You have passed the course successfully!")
    else:
        print("You have failed the course. You must repeat the course."\
              " Study carefully next time, this may be your last time.")
        if not passed_formative:
            print("↪ Your formative grade is below the average.")
        if not passed_summative:
            print("↪ Your summative grade is below the average.")


if __name__ == "__main__":
    assignments = prompting()
    formative_total, summative_total, total_grade, assignments_avg, formative_avg, summative_avg, total_weight = categorization(assignments)
    display_results(assignments, formative_total, summative_total, total_grade, assignments_avg, formative_avg, summative_avg, total_weight)