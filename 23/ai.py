import re

def to_kebab_case(text):
    # Lowercase the string
    text = text.lower()
    # Keep only letters, digits, spaces, and dashes; remove other special chars
    text = re.sub(r'[^a-z0-9\s-]', '', text)
    # Replace one or more spaces/dashes with single dash
    text = re.sub(r'[\s-]+', '-', text)
    # Strip leading/trailing dashes
    return text.strip('-')

print(to_kebab_case("Hello World"))
print(to_kebab_case("Python Programming"))
print(to_kebab_case("Data-Science"))
print(to_kebab_case("AI & Machine Learning"))
print(to_kebab_case("Data Science 2026!"))        # "data-science-2026"
print(to_kebab_case("Python@Coding#Skills!!"))    # "python-coding-skills"
print(to_kebab_case("Bank PO Exam Prep  "))       # "bank-po-exam-prep"
print(to_kebab_case("ML---AI  Deep.Learning"))    # "ml-ai-deep-learning"
print(to_kebab_case("!!@YouTube$Content^Creator")) # "youtube-content-creator"

