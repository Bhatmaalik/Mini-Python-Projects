def count_file_stats(filename):
    with open(filename, 'r', encoding='utf-8') as file:
        content = file.read()

    # Count words
    words = content.split()
    num_words = len(words)

    # Count characters
    num_chars = len(content)

    # Count lines
    num_lines = len(content.splitlines())

    return num_words, num_chars, num_lines


# Main
filename = input("Enter the filename: ")

try:
    w, c, l = count_file_stats(filename)

    print(f"\n--- File Statistics for '{filename}' ---")
    print(f"Words      : {w}")
    print(f"Characters : {c}")
    print(f"Lines      : {l}")

except FileNotFoundError:
    print("File not found. Please check the filename.")