import csv
import random

# === Step 1: Load questions and answers from CSV ===
def load_questions_from_csv(file_path):
    questions = []
    answers = {}
    
    with open(file_path, 'r', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for i, row in enumerate(reader, 1):
            q_text = row['Question']
            options = [
                f"A. {row['OptionA']}",
                f"B. {row['OptionB']}",
                f"C. {row['OptionC']}",
                f"D. {row['OptionD']}"
            ]
            answer = row['Answer'].strip().upper()
            
            questions.append((q_text, options))
            answers[i] = answer
    
    print(f"DEBUG: Loaded {len(questions)} questions")
    print(f"DEBUG: Loaded {len(answers)} answers")
    return questions, answers


# === Step 3: Run the quiz ===
def run_quiz(questions, answers):
    score = 0
    # Limit to 50 questions
    num_questions = min(21, len(questions))
    question_numbers = list(range(1, len(questions) + 1))
    random.shuffle(question_numbers)
    question_numbers = question_numbers[:num_questions]  # Take only first 50
    total = num_questions

    print("\n=== CPS 633 Security Quiz ===")
    print(f"You will be asked {total} random questions.")
    print("Type A, B, C, or D for each question.\n")

    for q_num in question_numbers:
        q_text, options = questions[q_num - 1]
        print(f"\nQ{q_num}. {q_text}")
        for opt in options:
            print(opt)

        user_ans = input("Your answer: ").strip().upper()
        
        # Extract just the letter (A, B, C, or D) from user input
        if user_ans and user_ans[0] in 'ABCD':
            user_ans = user_ans[0]
        
        correct = answers.get(q_num, None)
        if correct:
            correct = correct.strip().upper()
            # Extract just the letter if the answer key has extra characters
            if correct and correct[0] in 'ABCD':
                correct = correct[0]

        if user_ans == correct:
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Wrong! Correct answer: {correct}")

    print(f"\n=== Quiz Complete ===")
    print(f"Your score: {score}/{total} ({(score/total)*100:.1f}%)")


# === Step 4: Main ===
if __name__ == "__main__":
    csv_file = "questions.csv"

    print("Loading questions and answers from CSV...")
    questions, answers = load_questions_from_csv(csv_file)

    if not questions:
        print("No questions found! Check CSV file formatting.")
        print("Make sure the questions.csv file exists and has the correct format.")
    elif not answers:
        print("No answers found! Check CSV file formatting.")
    else:
        # Show first question as sample
        if questions:
            print(f"\nDEBUG: First question preview:")
            print(f"  Q: {questions[0][0][:100]}...")
            print(f"  Options: {len(questions[0][1])} options")
        run_quiz(questions, answers)
