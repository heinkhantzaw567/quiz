import docx
import csv
import re

# === Step 1: Extract answers from answer key ===
def load_answers(answer_file):
    doc = docx.Document(answer_file)
    answers = {}
    for para in doc.paragraphs:
        text = para.text.strip()
        # Split by newlines as answers might be in one big paragraph
        for line in text.split('\n'):
            line = line.strip()
            # Match formats like "1-B", "1–B", "1. B", "1 B"
            match = re.match(r"(\d+)[–\-\.\s]+([A-Da-d])", line)
            if match:
                num, ans = match.groups()
                answers[int(num)] = ans.upper()
    return answers


# === Step 2: Extract questions and options from the final DOCX ===
def load_questions(question_file):
    doc = docx.Document(question_file)
    questions = []
    q_text = None
    options = []
    
    for para in doc.paragraphs:
        text = para.text.strip()
        if not text:
            continue

        # Check if this paragraph contains ALL options with newlines
        # Format: "56. Question text\n A. Option1\n B. Option2\n C. Option3\n D. Option4"
        if '\n' in text:
            lines = [line.strip() for line in text.split('\n') if line.strip()]
            
            # Check if we have options in this paragraph
            has_options = any(re.match(r'^[A-D]\.', line) for line in lines)
            
            if has_options:
                # First line is the question
                q_line = lines[0]
                # Remove question number if present
                q_line = re.sub(r"^\d+\.\s*", "", q_line)
                
                # Extract all options from remaining lines
                temp_options = []
                for line in lines[1:]:
                    opt_match = re.match(r'^([A-D])\.\s*(.+)', line)
                    if opt_match:
                        temp_options.append(opt_match.group(2).strip())
                
                # If we got 4 options, save this question
                if len(temp_options) == 4:
                    questions.append((q_line, temp_options))
                    continue
        
        # Original format: Check if this is an option line
        option_match = re.match(r"^([A-D])[\.\)]\s*(.+)", text)
        if option_match:
            letter, option_text = option_match.groups()
            options.append(option_text.strip())
            
            # If we have 4 options, save the question
            if len(options) == 4:
                if q_text:
                    # Remove question numbers like "148. " from start
                    q_text = re.sub(r"^\d+\.\s*", "", q_text)
                    questions.append((q_text, options))
                q_text = None
                options = []
        # Everything else is part of a question
        else:
            # If we already have a question, append to it
            if q_text:
                q_text += " " + text
            else:
                q_text = text

    # Append last question if exists
    if q_text and len(options) == 4:
        q_text = re.sub(r"^\d+\.\s*", "", q_text)
        questions.append((q_text, options))

    return questions


# === Step 3: Write to CSV ===
def write_to_csv(questions, answers, output_file="questions.csv"):
    with open(output_file, "w", newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Question", "OptionA", "OptionB", "OptionC", "OptionD", "Answer"])

        for i, (question, opts) in enumerate(questions, 1):
            # Ensure exactly 4 options
            while len(opts) < 4:
                opts.append("")
            ans = answers.get(i, "")
            writer.writerow([question, *opts[:4], ans])

    print(f"✅ Conversion complete! Saved as {output_file}")


# === Step 4: Run ===
if __name__ == "__main__":
    questions_file = "CPS 633 Sample Questions_Final.docx"
    answers_file = "CPS 633 Sample Questions_Answer Key.docx"

    print("Loading questions and answers...")
    questions = load_questions(questions_file)
    answers = load_answers(answers_file)

    print(f"Found {len(questions)} questions and {len(answers)} answers.")
    write_to_csv(questions, answers)
