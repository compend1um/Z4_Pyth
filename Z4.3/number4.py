
def read_text():
    text = ""
    with open("../sourses/4_3_4.txt", encoding="utf-8") as f:
        text = f.read()

    return text


def func():
    """
    (номер телефона, позиция вхождения первого символа номера телефона в тексте)

    :return:
    """

    res = []
    cnt_all = 0

    for x in all_text:
        cnt_all += 1
        if x == "+":
            res.append((all_text[cnt_all - 1 : cnt_all + 15], cnt_all))

    print_list(res)


def print_list(l):
    for x in l:
        print(f"Ph. number: {x[0]} Pos: {x[1]}")


#=================================================

all_text = read_text()

func()

