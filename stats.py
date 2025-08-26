from collections import Counter

def get_num_words(filepath):

    with open(filepath) as f:
        content = f.read()

        words_list = content.split()

        num_words =  len(words_list)


        print(f"Found {num_words} total words")

def get_num_chars(filepath):

    with open(filepath) as f:
        content = f.read()

    char_counts = Counter(content.lower())

    sorted_counts = sort_dict(char_counts)

    for key,value in sorted_counts.items():
        if key.isalpha():
            print(f"{key}: {value}")




def sort_dict(content_dict):


    sorted_list = sorted(content_dict.items(), key=lambda item:item[1], reverse=True)

    return dict(sorted_list)
    
