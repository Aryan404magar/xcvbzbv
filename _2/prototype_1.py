import random

# ====== Sample Cases ======
cases = [
    {
        "disease": "Pneumonia",
        "age": 45,
        "symptoms": ["fever", "productive cough", "chest pain"],
        "answers": {
            "Does the patient have fever?": "Yes",
            "Is the cough productive?": "Yes",
            "Is there chest pain?": "Yes",
            "Is there family history?": "Don't know"
        }
    },
    {
        "disease": "Migraine",
        "age": 22,
        "symptoms": ["headache", "nausea", "light sensitivity"],
        "answers": {
            "Does the patient have fever?": "No",
            "Is the cough productive?": "No",
            "Is there chest pain?": "No",
            "Does light worsen symptoms?": "Yes"
        }
    },
    {
        "disease": "Diabetes",
        "age": 50,
        "symptoms": ["increased thirst", "frequent urination", "fatigue"],
        "answers": {
            "Does the patient have fever?": "No",
            "Is the cough productive?": "No",
            "Is there chest pain?": "Maybe",
            "Is there excessive thirst?": "Yes"
        }
    }
]

# ====== Game Loop ======
def play_game():
    case = random.choice(cases)
    print("\n--- New Patient Case ---")
    print(f"Age: {case['age']}")
    print("Symptoms:", ", ".join(case['symptoms']))

    questions = list(case["answers"].keys())
    asked = 0
    max_questions = 5

    while asked < max_questions:
        print("\nQuestions you can ask:")
        for i, q in enumerate(questions, start=1):
            print(f"{i}. {q}")
        try:
            choice = int(input(f"Choose a question (1-{len(questions)}): "))
            if choice < 1 or choice > len(questions):
                print("Invalid choice. Try again.")
                continue
        except ValueError:
            print("Please enter a number.")
            continue

        question = questions[choice-1]
        print("Game:", case["answers"][question])
        asked += 1

    # Guessing phase
    guess = input("\nYour final guess for the disease: ")
    if guess.strip().lower() == case["disease"].lower():
        print(f"✅ Correct! The patient has {case['disease']}.")
    else:
        print(f"❌ Wrong. The correct answer was {case['disease']}.")

# ====== Main ======
if __name__ == "__main__":
    while True:
        play_game()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            break
