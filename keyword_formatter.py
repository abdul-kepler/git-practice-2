# keyword_formatter.py
# Practice: Clean and format user keywords

# Simulated user input (messy data)
raw_keyword = "  Best RUNNING shoes 2024  "

# Step 1: Clean the keyword
cleaned = raw_keyword.strip()        # Remove extra spaces
normalized = cleaned.lower()         # Lowercase for consistency

# Step 2: Extract info
word_count = len(normalized.split())
char_count = len(normalized)

# Step 3: Create formatted output
print("=== Keyword Analysis ===")
print(f"Original: '{raw_keyword}'")
print(f"Cleaned:  '{normalized}'")
print(f"Words: {word_count}")
print(f"Characters: {char_count}")

# Step 4: Simple validation
is_valid = word_count >= 2 and char_count <= 50
print(f"Valid keyword: {is_valid}")