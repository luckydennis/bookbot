from stats import get_num_words 
from stats import get_num_chars
import sys
def main():


    print("============ BOOKBOT ============")


    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    frankenstein_file_path = sys.argv[1]


    print(f"Analyzing book found at {frankenstein_file_path}...")


    print("----------- Word Count ----------")

    get_num_words(frankenstein_file_path)

    print("--------- Character Count -------")

    get_num_chars(frankenstein_file_path)

    print("============= END ===============")


if __name__ == "__main__":
    # This block ensures that main() is called only when the script is executed directly,
    # not when it's imported as a module into another script.
    main()
