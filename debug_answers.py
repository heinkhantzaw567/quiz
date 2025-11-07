import docx

# Check what's actually in the answer key file
doc = docx.Document("CPS 633 Sample Questions_Answer Key.docx")

print("=== First 20 paragraphs from answer key ===\n")
for i, para in enumerate(doc.paragraphs[:20]):
    text = para.text.strip()
    if text:
        print(f"{i+1}: '{text}'")

print("\n=== All paragraphs (first 100 chars each) ===\n")
for i, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    if text:
        print(f"{i+1}: '{text[:100]}'")
