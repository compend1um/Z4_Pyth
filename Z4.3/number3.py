

def read_text():
    text = ""
    with open("../sourses/4_3_3.txt", encoding="utf-8") as f:
        for abzac in f.read().split("\n"):
           text += abzac

    return text


def func(text):
    """
    требуемый список из кортежей на выходе
    (число, позиция вхождения первого символа числа в тексте, длина числа)


    :return:
    """
    cnt_all_symbs = 0
    #current_p1, current_p2 = 1, 0
    current_word= ""

    result = []
    for x in text:
        cnt_all_symbs += 1

        if x not in stop_list:
            current_word += x
        else:
            #current_p2 = cnt_all_symbs - 1
            if current_word.isdigit():
                result.append((current_word, cnt_all_symbs - len(current_word), len(current_word)))
                current_word = ""
            else:
                current_word = ""

    print_list(result)
    return None


def print_list(list):
    for x in list:
        print(f"Num: {x[0]} Pos: {x[1]}, len: {x[2]}")


def set_position(text):
    new_text = ""

    start, stop = None, None

    print("\nВведите старт и стоп.\n"
          "Если хотите прочитать весь текст,\n"
          "- оставьте параметры пустыми.\n")

    start = input("Start: ")
    stop = input("Stop: ")

    if stop == "" and start == "":
        new_text = text
    else:
        for x in range(int(start) - 1, int(stop)):
            new_text += x

    return new_text



# def read_fragment(start, stop) -> list:
#     read_text = ""
#     for x in range(int(start) - 1, int(stop)):
#         read_text += ([x])
#
#     return read_text


# ===================================
stop_list = [" ", ".", ",", "!", ";", "?", ":", "-", "—", "«", "»", "(", ")", "..."]

all_text:str = read_text()

fragment_text = set_position(all_text)

func(fragment_text)

