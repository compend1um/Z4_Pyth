

def read_text():
    with open("../sourses/4_3_6.txt", encoding="utf-8") as f:
        text = f.read()

    return text


def func():
    """
    словарь имён (Ключ) и (значение): кортеж из списков позиции их
    использования и количества упоминаний
    """
    cnt_all = 0
    current_word = ""

    targets:list = ["Ленский", "Онегин", "Татьяна", "Ольга"]
    dict = {trgt : [] for trgt in targets}

    for x in all_text:
        cnt_all += 1

        if x not in stop_list:
            current_word += x
        else:
            if current_word in targets:
                dict[current_word].append(cnt_all - len(current_word))

            current_word = ""

    print_(dict)



def print_(dict):
    sorted_dict = sorted(dict.items(), key=lambda x: len(x[1]))
    for key, vals in sorted_dict:
        print(f"Имя: {key} количествo упоминаний: {len(vals)} Pos: {vals} ")


stop_list = [" ", ".", ",", "!", ";", "?", ":", "-", "—", "«", "»", "(", ")", "...", "\n"]

all_text = read_text()

func()


