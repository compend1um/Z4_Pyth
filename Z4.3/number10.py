
def read_text():
    with open("../sourses/4_3_9_10.txt", encoding="utf-8") as f:
        text = f.read()

    return text


def func():
    """
    """
    cnt_all = 0
    current_word = ""

    #targets:list = ["культура", "информация", "политическая", "ответственность"]
    #dict = {trgt : [] for trgt in targets}
    dict = {}

    for x in all_text:
        cnt_all += 1
        if x not in stop_list:
            current_word += x.lower()
        else:
            if current_word in dict and current_word != "":
                dict[current_word].append(cnt_all - len(current_word))
            elif current_word != "":
                dict[current_word] = [(cnt_all - len(current_word))]

            current_word = ""

    print_(dict)


def print_(dict):
    sorted_dict = sorted(dict.items(), key=lambda x: len(x[1]), reverse=True)
    for key, vals in sorted_dict:
        print(f"Слово: {key} | количествo упоминаний: {len(vals)} | Pos: {vals} ")


stop_list = [" ", " ", ".", ",", "!", ";", "?", ":", "-", "—", "«", "»", "(", ")", "...", "\n", "    "]

all_text = read_text()

func()



