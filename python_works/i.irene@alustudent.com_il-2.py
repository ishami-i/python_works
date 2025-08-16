# This script compares two essays for plagiarism checking and counts occurrences of a specific word in both essays.
# Import module for comparing text similarities in essays
import difflib

# Function to read two text documents (essay1.txt and essay2.txt) and store their content using appropriate data structures.
def read_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()

# Function to compare the essays to detect plagiarism
def compare_essays(essay1, essay2):
    seq = difflib.SequenceMatcher(None, essay1, essay2)
    return seq.ratio()

# Function to Identify words that appear in both essays and print the number of times it appears in both first essay and second essay
def word_count_in_essays(word, essay1, essay2):
    word = word.lower()
    count1 = essay1.lower().split().count(word)
    count2 = essay2.lower().split().count(word)
    return (count1, count2)

# Function to get all unique words (union) from both essays
def get_union_of_words(essay1, essay2):
    words1 = set(essay1.lower().split())
    words2 = set(essay2.lower().split())
    return words1 | words2  # union of both sets

# Function to check if a word is found in either or both essays and return True/False as the answer
def search_word_in_essays(word, essay1, essay2):
    word = word.lower()
    return word in essay1.lower() or word in essay2.lower()

# Main program logic
def main():
    print("Welcome to Plagiarism Checker")

    # Read essays from files
    essay1 = read_file("essay-1.txt")
    essay2 = read_file("essay-2.txt")

    # Asking user to enter a word to search the times the word appears in Essay 1 and in Essay 2
    word = input("Enter a word to check its count in both essays: ").strip()

    # Check if the word is found in both essays and get counts
    if search_word_in_essays(word, essay1, essay2):
        count1, count2 = word_count_in_essays(word, essay1, essay2)
        print(f"'{word}' appears {count1} times in Essay 1 and {count2} times in Essay 2.")
    else:
        print(f"'{word}' not found in either essay.")
    
    # Calculate and display union of all unique words
    union = get_union_of_words(essay1, essay2)
    print(f"Union (all unique words): {union}")
    print(f"Total unique words in both essays: {len(union)}")

    # Compare essays and give plagiarism percentage
    similarity = compare_essays(essay1, essay2)
    percentage = similarity * 100
    print(f"Similarity: {percentage:.2f}%")

    # Checking for plagiarism status if it's found or not
    if percentage >= 50:
        print("Plagiarism detected!")
    else:
        print("No plagiarism detected.")


# Run main if this script is executed directly
if __name__ == "__main__":
    main()