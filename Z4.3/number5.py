

def read_file():
    with open("../sourses/4_3_5.txt", encoding="utf-8") as f:
        list = f.read()

    return list


def func():
    """
    (номер предложения в тексте, позиция вхождения первого символа
    предложения в тексте, число слов в предложении, число символов
    в предложении, вид предложения:
    повествовательное, вопросительное, восклицательное)
    :return:
    """
    current_sentence = ""
    cnt_all, sentence_cnt = 0, 1
    flag = False
    res = []

    for x in all_text:
        cnt_all += 1

        if flag:
            flag = False
            continue

        if x not in flag_list:
            current_sentence += x
        else:
            current_sentence += x

            res.append((sentence_cnt, cnt_all - len(current_sentence) + 1,
            calculate_words(current_sentence), len(current_sentence), calculate_sentense_type(current_sentence)))

            current_sentence = ""
            sentence_cnt += 1
            flag = True

    print_(res)


def calculate_words(current_sentence):
    cnt = 0
    for _ in current_sentence.split():
        cnt+= 1
    return cnt


def calculate_sentense_type(current_sentence):
    last_symb = current_sentence[-1]
    if last_symb == ".": return "Повествовательное"
    elif last_symb == "!": return "Восклицательное"
    elif last_symb == "?": return "Вопросительное"
    else: exit("ошибка типа предложения")


def print_(l):
    for x in l:
        print(
            f"N{x[0]} Pos: {x[1]} число слов: {x[2]} число символов:"
            f"{x[3]} вид предложения: {x[4]}"
        )

flag_list = ["?", "!", "."]

all_text:str = read_file()

func()