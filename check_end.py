import docx

doc = docx.Document("CPS 633 Sample Questions_Final.docx")

print(f"Total paragraphs: {len(doc.paragraphs)}")
print(f"Total tables: {len(doc.tables)}")
print(f"Total sections: {len(doc.sections)}")

# Show last 20 paragraphs
print("\n=== Last 20 paragraphs ===\n")
for i, para in enumerate(doc.paragraphs[-20:], len(doc.paragraphs)-19):
    text = para.text.strip()
    if text:
        print(f"{i}: '{text}'")
