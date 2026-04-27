import matplotlib.pyplot as plt


def menu():
    print(
        "\n"
        "1. прочитать текст",
        "2. статистика по словам",
        "3. статистика по предложениям",
        "0. покинуть",
        sep="\n"
    )

def test_read(list):
    for x in list:
        print(x, end=" ")

def open_file():
    text_list = []
    with open("GOGOL.txt", encoding="utf-8") as file:
        for x in file.read().split():
            text_list.append(x)

    return text_list


def Z1(all_text):
    """
    функция печатает выбранный пользовалетем текст
    как с символа до символа, так и полностью
    :return None # изменяет read_text для 3 задания
    """

    start, stop = None, None

    print("\nВведите старт и стоп.\n"
          "Если хотите прочитать весь текст,\n"
          "- оставьте параметры пустыми.\n")

    start = input("Start: ")
    stop = input("Stop: ")

    if stop == "" and start == "":
        read_text = all_text
    else:
        read_text = read_fragment(start, stop)

    return read_text


# "прочитать" файл из тхт
def read_fragment(start, stop) -> list:
    read_text = []
    for x in range(int(start) - 1, int(stop)):
        read_text.append(all_text[x])

    return read_text


# статистика по словам
def Z2():
    N2a()
    N2b()
    N2c()
    N2d()
    N2e()

def N2a():
    cnt = 0
    for word in read_text:
        cnt += 1 if word not in stop_list else 0

    print("a. количество слов ", "=> ", cnt, sep='')


def N2b():
    """
    добавляет в лист количество букв слова из итерируемого листа

    далее удаляет "нулевые" слова из списка - знаки препинания, окруженные пробелами
    :return:
    """

    size_words_list = []
    for word in read_text:
        size_words_list.append(len(word) if word[-1] not in stop_list else len(word) - 1)

    while 0 in size_words_list:
        size_words_list.remove(0)

    print("b. размеры слов\n", "=> ", size_words_list, sep='')


def N2c():
    """
    содержимое словаря:
    количество букв в слове : частота употреблений в тексте
    :return:
    """

    for word in read_text:
        len_word = len(word) if word[-1] not in stop_list else len(word) - 1

        if len_word in dict: dict[len_word] += 1
        else: dict[len_word] = 1


    del dict[0]
    print("c. размер слова => частота употребления в тексте")
    for i in sorted(dict):
        print(f"{i} букв встрелились {dict[i]} раз")
        #if dict[cnt] == 0: break


def N2d():

    while True:
        ascending:bool = request_ascending()
        param_is_key:bool = request_param()

        if param_is_key:
            for i in sorted(dict, key=lambda x: x, reverse=not ascending):
                print(f"{i} букв встрелились {dict[i]} раз")
        if not param_is_key:
            for key, val in sorted(dict.items(), key=lambda x: x[1], reverse=not ascending):
                print(f"{key} букв встрелились {val} раз")

        print("повторить сортировку?")
        if input("select 1/0 => ") != "1": break


def request_ascending():
    print("упорядочивать зависимость по возрастанию?")
    return True if input("Select 1/0 => ") == "1" else False


def request_param():
    print("упорядочивать по",
          "1. размеру слова",
          "2. частоте употребений слова в тексте",
          sep="\n")

    return True if input("Select 1/2 => ") == "1" else False


def N2e():

    x = sorted(dict.keys())
    y = []

    for key in x:
        y.append(dict[key])

    # gistogramm
    plt.figure()
    plt.bar(x, y)
    plt.xlabel("Размер слова")
    plt.ylabel("Частота")
    plt.show()

    # graphic
    plt.figure()
    plt.plot(x, y, marker="o")
    plt.xlabel("Размер слова")
    plt.ylabel("Частота")
    plt.show()


def split_by_point(text):
    """
    берет прочитанный по усмотрению пользователя read text (список из списков, где каждый список - слово)
    :return: список из строк, каждая из которых - предложение до точки, воскл. или вопрос. знака

    буфер наполняется словами, пока не встретит один из стоп-символов. в таком случае наполненная до
    точки строка аппендится в рез.лист и очищается для наполнения новым предложением.
    """
    result_list = []
    bufer = ""
    for word in text:
        if word[-1] not in [".", "!", "?"]: bufer += word + " "
        else: bufer += word; result_list.append(bufer); bufer = ""

    return result_list



def Z3():
    string_text = split_by_point(read_text)
    Z3a(string_text)
    Z3b(string_text)
    Z3c()
    Z3d()
    Z3e()


def Z3a(string_text):
    """Подсчитать количество предложений в тексте"""

    print("a. количество слов ", "=> ", len(string_text), sep='')


def Z3b(string_text):
    """найти размеры предложений"""
    size_sentence_list = []
    for sentence in string_text:

        size_sentence_list.append(len(sentence.split()))

    print("b. размеры предложений\n", "=> ", size_sentence_list, sep='')


def Z3c():
    pass


def Z3d():
    pass


def Z3e():
    pass




#=========================================


all_text = open_file()
stop_list = [".", ",", "!", ";", "?", ":", "-", "—", "«", "»", "(", ")", "..."]
read_text = None
flag = False
dict = {}

while True:

    menu()
    sel = int(input(":::"))

    if sel == 1: read_text = Z1(all_text); flag = True
    elif sel == 2 and flag: Z2()
    elif sel == 3 and flag: Z3()
    elif sel == 0: break
    else: print("'Прочитайте' текст или введите корректный номер команды")




