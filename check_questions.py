import docx

# Check what's actually in the questions file
doc = docx.Document("CPS 633 Sample Questions_Final.docx")

print(f"=== Total paragraphs: {len(doc.paragraphs)} ===\n")

# Count all non-empty paragraphs
non_empty = 0
for para in doc.paragraphs:
    if para.text.strip():
        non_empty += 1

print(f"Non-empty paragraphs: {non_empty}\n")

print("=== First 50 paragraphs ===\n")
for i, para in enumerate(doc.paragraphs[:50]):
    text = para.text.strip()
    if text:
        print(f"{i+1}: '{text[:100]}'")

print("\n=== Paragraphs 100-150 ===\n")
for i, para in enumerate(doc.paragraphs[100:150], 100):
    text = para.text.strip()
    if text:
        print(f"{i+1}: '{text[:100]}'")
