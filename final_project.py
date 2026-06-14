"""
CyberAware - Cybersecurity Awareness Quiz Platform

Author: Kelvin Mtalabu
"""

import random
import os

HIGH_SCORE_FILE = "cyberaware_highscore.txt"


# FILE FUNCTIONS
def load_high_score():
    """Load high score from file."""
    if os.path.exists(HIGH_SCORE_FILE):
        with open(HIGH_SCORE_FILE, "r") as file:
            content = file.read().strip()
            if content.isdigit():
                return int(content)
    return 0


def save_high_score(score):
    """Save high score to file."""
    with open(HIGH_SCORE_FILE, "w") as file:
        file.write(str(score))


# QUIZ DATA


questions = {
    "Password Security": [
        {
            "question": "Which password is the strongest?",
            "options": [
                "password123",
                "John1999",
                "P@55w0rd!",
                "T7#vQ9@Lm$2Z"
            ],
            "answer": 4,
            "difficulty": "Easy"
        },
        {
            "question": "How often should you change important passwords?",
            "options": [
                "Never",
                "When compromised or suspected compromised",
                "Every day",
                "Once every 10 years"
            ],
            "answer": 2,
            "difficulty": "Medium"
        }
    ],

    "Phishing Awareness": [
        {
            "question": "What is phishing?",
            "options": [
                "Fishing online",
                "A cyberattack that tricks users into revealing information",
                "A software update",
                "An antivirus tool"
            ],
            "answer": 2,
            "difficulty": "Easy"
        },
        {
            "question": "Which is a sign of a phishing email?",
            "options": [
                "Professional language",
                "Unexpected request for sensitive information",
                "Valid company address",
                "Personalized communication"
            ],
            "answer": 2,
            "difficulty": "Medium"
        }
    ],

    "Internet Safety": [
        {
            "question": "What should you do before clicking a link?",
            "options": [
                "Click immediately",
                "Share with friends",
                "Verify the source",
                "Ignore it"
            ],
            "answer": 3,
            "difficulty": "Easy"
        },
        {
            "question": "Using public Wi-Fi for banking is:",
            "options": [
                "Always safe",
                "Recommended",
                "Risky",
                "Required"
            ],
            "answer": 3,
            "difficulty": "Medium"
        }
    ],

    "Device Security": [
        {
            "question": "What does MFA stand for?",
            "options": [
                "Multi-Factor Authentication",
                "Mobile File Access",
                "Managed Firewall Application",
                "Main Function Access"
            ],
            "answer": 1,
            "difficulty": "Easy"
        },
        {
            "question": "Why are software updates important?",
            "options": [
                "They make devices heavier",
                "They fix security vulnerabilities",
                "They remove files",
                "They reduce performance"
            ],
            "answer": 2,
            "difficulty": "Medium"
        }
    ]
}


# DISPLAY FUNCTIONS


def welcome():
    print("\n" + "=" * 55)
    print("🔐 WELCOME TO CYBERAWARE")
    print("Cybersecurity Awareness Quiz Platform")
    print("=" * 55)


def show_categories():
    print("\nAvailable Categories:")
    categories = list(questions.keys())

    for i, category in enumerate(categories, start=1):
        print(f"{i}. {category}")

    return categories


def choose_category():
    categories = show_categories()

    while True:
        try:
            choice = int(input("\nChoose a category number: "))

            if 1 <= choice <= len(categories):
                return categories[choice - 1]

            print("Please choose a valid category.")

        except ValueError:
            print("Enter a number.")


def choose_difficulty():
    print("\nDifficulty Levels")
    print("1. Easy")
    print("2. Medium")
    print("3. All")

    while True:
        choice = input("Choose difficulty: ")

        if choice == "1":
            return "Easy"
        elif choice == "2":
            return "Medium"
        elif choice == "3":
            return "All"

        print("Invalid choice.")


# QUIZ FUNCTIONS
def get_questions(category, difficulty):
    category_questions = questions[category]

    if difficulty == "All":
        return category_questions

    filtered = []

    for q in category_questions:
        if q["difficulty"] == difficulty:
            filtered.append(q)

    return filtered


def ask_question(question_data):
    print("\n" + "-" * 50)
    print(question_data["question"])
    print("-" * 50)

    options = question_data["options"]

    for i, option in enumerate(options, start=1):
        print(f"{i}. {option}")

    while True:
        try:
            answer = int(input("\nYour answer (1-4): "))

            if 1 <= answer <= 4:
                break

            print("Choose between 1 and 4.")

        except ValueError:
            print("Please enter a number.")

    if answer == question_data["answer"]:
        print("✅ Correct!")
        return True

    correct = options[question_data["answer"] - 1]
    print(f"❌ Incorrect. Correct answer: {correct}")
    return False


def run_quiz(category, difficulty):
    selected_questions = get_questions(category, difficulty)

    if len(selected_questions) == 0:
        print("No questions found.")
        return 0, 0

    random.shuffle(selected_questions)

    score = 0

    print(f"\nStarting {category} Quiz...")
    print(f"Difficulty: {difficulty}")

    for question in selected_questions:
        if ask_question(question):
            score += 1

    return score, len(selected_questions)



# PERFORMANCE FUNCTIONS
def give_feedback(percentage):
    print("\nPersonalized Feedback")

    if percentage >= 90:
        print("🏆 Cybersecurity Expert!")
    elif percentage >= 70:
        print("🎯 Great job! Strong awareness.")
    elif percentage >= 50:
        print("📘 Good effort. Keep learning.")
    else:
        print("⚠️ More cybersecurity training recommended.")


def show_summary(score, total):
    percentage = (score / total) * 100

    print("\n" + "=" * 55)
    print("QUIZ SUMMARY")
    print("=" * 55)

    print(f"Score: {score}/{total}")
    print(f"Percentage: {percentage:.1f}%")

    give_feedback(percentage)

    high_score = load_high_score()

    if score > high_score:
        save_high_score(score)
        print("\n🎉 NEW HIGH SCORE!")
        print(f"High Score: {score}")
    else:
        print(f"\nCurrent High Score: {high_score}")


# MAIN PROGRAM


def main():
    welcome()

    while True:
        print("\nMAIN MENU")
        print("1. Start Quiz")
        print("2. View High Score")
        print("3. Exit")

        choice = input("\nSelect option: ")

        if choice == "1":
            category = choose_category()
            difficulty = choose_difficulty()

            score, total = run_quiz(category, difficulty)

            if total > 0:
                show_summary(score, total)

        elif choice == "2":
            print(f"\n🏅 High Score: {load_high_score()}")

        elif choice == "3":
            print("\nThank you for using CyberAware!")
            print("Stay safe online. 🔐")
            break

        else:
            print("Invalid choice. Try again.")


main()