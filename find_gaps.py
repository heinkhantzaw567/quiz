import docx
import re

doc = docx.Document("CPS 633 Sample Questions_Final.docx")

# Find all paragraphs that look like questions
question_paras = []
for i, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    # Look for numbered questions
    if re.match(r'^(\d+)\.\s', text):
        num = int(re.match(r'^(\d+)\.', text).group(1))
        question_paras.append((num, i, text[:100]))

# Show some gaps
print(f"Found {len(question_paras)} numbered items\n")
print("Checking for gaps:\n")
prev_num = 0
for num, idx, text in question_paras:
    if num > prev_num + 1:
        print(f"GAP: {prev_num} -> {num}")
        print(f"  Para {idx}: {text}\n")
    prev_num = num

print(f"\nLast question: {question_paras[-1][0]}")
