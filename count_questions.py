import docx
import re

doc = docx.Document("CPS 633 Sample Questions_Final.docx")

q_count = 0
q_text = None
options = []

for i, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    if not text:
        continue
    
    # Check if option
    if re.match(r"^[A-Da-d][\.\)]", text):
        options.append(text)
        if len(options) == 4:
            q_count += 1
            if q_count <= 5 or q_count > 150:
                print(f"\nQ{q_count}: {q_text[:80]}...")
                print(f"  Options: {len(options)}")
            q_text = None
            options = []
    else:
        if q_text:
            q_text += " " + text
        else:
            q_text = text

print(f"\n\nTotal questions found: {q_count}")
