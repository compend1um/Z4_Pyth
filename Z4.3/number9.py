def read_file(filename):
    with open(filename, encoding= "utf-8") as file:
        text = file.read()
    return text


def bag_of_words(all_text):
    result = {}
    current_word = ""

    for x in all_text:
        if x not in stop_list and x != " " and x != "\n":
            current_word += x.lower()
        else:
            if current_word != "":
                if current_word in result:
                    result[current_word] += 1
                else:
                    result[current_word] = 1
                current_word = ""

    if current_word != "":
        if current_word in result:
            result[current_word] += 1
        else:
            result[current_word] = 1

    return result


def print_bag(dict_):
    sorted_dict = sorted(dict_.items(), key=lambda x: x[1], reverse=True)

    print("\nМешок слов:\n")
    for key, value in sorted_dict:
        print(f"Слово: {key} | Количество: {value}")


def top_words(all_bags, top_n):
    common_words = {}

    for bag in all_bags:
        for key in bag:
            if key in common_words:
                common_words[key] += bag[key]
            else:
                common_words[key] = bag[key]

    sorted_words = sorted(common_words.items(), key=lambda x: x[1], reverse=True)

    result = []
    for i in range(top_n):
        result.append(sorted_words[i][0])

    return result


def mean_and_variance(all_bags, words):
    result = {}

    for word in words:
        counts = []

        for bag in all_bags:
            if word in bag:
                counts.append(bag[word])
            else:
                counts.append(0)

        mean = sum(counts) / len(counts)

        variance = 0
        for x in counts:
            variance += (x - mean) ** 2
        variance = variance / len(counts)

        result[word] = (counts, mean, variance)

    return result


def print_stats(stats):
    print("\nСреднее и дисперсия:\n")
    for key in stats:
        print(f"Слово: {key}")
        print(f"Количество по статьям: {stats[key][0]}")
        print(f"Среднее: {stats[key][1]}")
        print(f"Дисперсия: {stats[key][2]}")
        print()


stop_list = [".", ",", "!", ";", "?", ":", "-", "—", "«", "»", "(", ")", "[", "]", "…"]

files_list = [
    "../sourses/4_3_9_10.txt",
    "../sourses/article2.txt",
    "../sourses/article3.txt",
    "../sourses/article4.txt",
    "../sourses/article5.txt",
    "../sourses/article6.txt"
]

all_bags = []

for file_name in files_list:
    text = read_file(file_name)
    bag = bag_of_words(text)
    all_bags.append(bag)

print_bag(all_bags[0])

top = top_words(all_bags, 10)
stats = mean_and_variance(all_bags, top)
print_stats(stats)