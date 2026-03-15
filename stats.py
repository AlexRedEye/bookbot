def get_num_words(text):
    return len(text.split())

def get_num_symbols(text):
    words = text.split()
    counts = {}

    for char in text:
        if char.lower() in counts:
            counts[char.lower()] += 1
        else:
            counts[char.lower()] = 1
    
    return counts

def sort_counts(counts):
    sorted_list = []

    for char, count in counts.items():
        new_dict = {"char": char, "num": count}
        sorted_list.append(new_dict)
    sorted_list.sort(reverse=True, key=sort_on)

    for item in sorted_list:
        if item["char"].isalpha():
            print(f"{item['char']}: {item['num']}")

def sort_on(d):
    return d["num"]
