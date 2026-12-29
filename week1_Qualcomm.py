

import os
import platform
import shutil
import sys
from datetime import datetime


def get_computer_baseline():
    """Collect basic, non-sensitive computer and Python information."""
    print("\n--- COMPUTER BASELINE ---")

    print(f"Operating system : {platform.system()} {platform.release()}")
    print(f"Computer type    : {platform.machine() or 'Not available'}")
    print(f"Processor        : {platform.processor() or 'Not available'}")
    print(f"CPU cores        : {os.cpu_count() or 'Not available'}")
    print(f"Python version   : {sys.version.split()[0]}")
    print(f"Python location  : {sys.executable}")

    # Check the disk space available in the current working directory.
    disk = shutil.disk_usage(os.getcwd())
    gb = 1024 ** 3

    print(f"Current folder   : {os.getcwd()}")
    print(f"Disk total       : {disk.total / gb:.2f} GB")
    print(f"Disk used        : {disk.used / gb:.2f} GB")
    print(f"Disk free        : {disk.free / gb:.2f} GB")

    return [
        f"Operating system: {platform.system()} {platform.release()}",
        f"Computer type: {platform.machine() or 'Not available'}",
        f"Processor: {platform.processor() or 'Not available'}",
        f"CPU cores: {os.cpu_count() or 'Not available'}",
        f"Python version: {sys.version.split()[0]}",
        f"Python location: {sys.executable}",
        f"Current folder: {os.getcwd()}",
        f"Disk total: {disk.total / gb:.2f} GB",
        f"Disk used: {disk.used / gb:.2f} GB",
        f"Disk free: {disk.free / gb:.2f} GB",
    ]


def ask_checklist(title, questions):
    """Ask Yes/No questions and return the student's responses."""
    print(f"\n--- {title} ---")
    answers = []

    for question in questions:
        while True:
            answer = input(f"{question} (yes/no): ").strip().lower()

            if answer in ("yes", "y"):
                answers.append(("YES", question))
                break
            elif answer in ("no", "n"):
                answers.append(("NO", question))
                break
            else:
                print("Please enter yes or no.")

    return answers


def command_line_practice():
    """Record whether the student practised basic navigation commands."""
    print("\n--- COMMAND-LINE AND FILE NAVIGATION PRACTICE ---")
    print("Practise these commands in your terminal before answering.")
    print("Windows PowerShell: pwd, dir, cd, mkdir, cd ..")
    print("Linux/Kali:         pwd, ls, cd, mkdir, cd ..")

    tasks = [
        "I displayed the current working directory.",
        "I listed the files and folders in a directory.",
        "I moved into another directory.",
        "I created a practice directory.",
        "I moved back to the parent directory.",
    ]

    return ask_checklist("PRACTICE RECORD", tasks)


def format_answers(section, answers):
    lines = [f"\n{section}"]
    for status, question in answers:
        lines.append(f"[{status}] {question}")
    return lines


def main():
    print("=" * 60)
    print(" WEEK 1 - BASELINE COMPUTING & DIGITAL SAFETY ASSESSMENT")
    print("=" * 60)

    student_name = input("\nStudent name: ").strip() or "Not provided"
    department = input("Department / class: ").strip() or "Not provided"
    assessment_date = datetime.now().strftime("%d-%m-%Y %H:%M")

    baseline = get_computer_baseline()

    digital_safety_questions = [
        "I use a strong, unique password for important accounts.",
        "I enable two-factor authentication where available.",
        "I do not open unknown links or suspicious email attachments.",
        "I download software only from trusted or approved sources.",
        "I keep my operating system and applications updated.",
        "I do not share passwords or one-time passwords (OTPs).",
        "I back up important academic files.",
        "I lock my computer when I leave it unattended.",
    ]

    lab_safety_questions = [
        "I use only software and tools approved by my instructor or lab.",
        "I do not change lab or system settings without permission.",
        "I do not run unknown scripts or commands.",
        "I save my work in the correct project folder.",
        "I report unusual system behaviour or security warnings.",
    ]

    digital_answers = ask_checklist(
        "DIGITAL SAFETY CHECKLIST", digital_safety_questions
    )
    lab_answers = ask_checklist("LAB SAFETY CHECKLIST", lab_safety_questions)
    navigation_answers = command_line_practice()

    report = [
        "WEEK 1 LEARNING REPORT",
        "Snapdragon AI Lab Build & Present Challenge 2026",
        "=" * 50,
        f"Student: {student_name}",
        f"Department / class: {department}",
        f"Assessment date: {assessment_date}",
        "",
        "1. COMPUTER BASELINE",
        *baseline,
        format_answers("2. DIGITAL SAFETY CHECKLIST", digital_answers),
        format_answers("3. LAB SAFETY CHECKLIST", lab_answers),
        format_answers("4. COMMAND-LINE PRACTICE", navigation_answers),
        "",
        "5. REFLECTION",
        "What I learned:",
        "[Write a short reflection here.]",
        "",
        "What I need to improve:",
        "[Write the areas you need to improve here.]",
        "",
        "Evidence / screenshot filenames:",
        "[Add the names of your screenshots or exercise files here.]",
        "",
        "Note: This report records self-assessment answers. It does not",
        "perform a security scan or certify that the computer is secure.",
    ]

    # Flatten the report because some checklist sections are lists.
    flattened_report = []
    for item in report:
        if isinstance(item, list):
            flattened_report.extend(item)
        else:
            flattened_report.append(item)

    filename = "week1_learning_report.txt"
    with open(filename, "w", encoding="utf-8") as file:
        file.write("\n".join(flattened_report))

    print("\n" + "=" * 60)
    print("Assessment completed.")
    print(f"Your report has been saved as: {filename}")
    
    print("=" * 60)


if __name__ == "__main__":
    main()
