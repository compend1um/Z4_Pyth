

def import_txt():
    text = []
    with open("GOGOL.txt", encoding="utf-8") as file:
        for x in file.read().split():
            text.append(x)

    return text


def test_read(string):
    print()


def replace_words():
    """
    пошагово перебирает исходный список текста, назначая первый и второй эл-нт в паре

    частные случаи:

    1. второе слово - под запретом
    добавляется третий эл-т из последовательности (следующий),
    замена слов местами происходит между первым и третьим словами,
    второе (запрет. символ) аппендится между ними

    2. первое слово под запретом
    запрещенный символ добавляется в результатный список
    новая итерация начинается с бывшего второго элемента

    3. ни первое , ни второе слово не запрещено
    вызываются функции для замены слов с сохранением
    знаков препинания в штатном режиме

    :return: лист, содержащий строки. соседние слова заменены
    """
    replaced_text = []
    i = 1
    while i < len(text):
        first, second = text[i - 1], text[i]

        if second in stop_list:
            three = text[i + 1]
            new_first, new_three = exchange_last_symb(first, three)
            replaced_text.append(new_first)
            replaced_text.append(second)
            replaced_text.append(new_three)
            i += 3


        elif first in stop_list:
            replaced_text.append(first)
            i += 1

        else:
            new_first, new_second = exchange_last_symb(first, second)
            replaced_text.append(new_first)
            replaced_text.append(new_second)
            i += 2

    return replaced_text



def exchange_last_symb(first, second):
    """
    вызывает другие функции для замены слов, но сохранения символов в конце слов
    only_words : меняет слова местами, удаляя запятые
    only_last_symb : пишет в last_ знак препинания из старого слова, если он там есть
    :return: приписывает новому слову знак, поменянный в only_last_symb и возвращает
    """
    new_1, new_2 = only_words(first, second)
    last_1, last_2 = only_last_symb(first, second)

    return new_1 + last_1, new_2 + last_2



def only_words(a, b):
    """
    возвращает слова, меняя их местами. удаляет знаки препинания на конце
    """
    for x in b, a:
        if x[-1] in stop_list:
            yield x[:-1]
        else:
            yield x


def only_last_symb(a, b):
    """
    очищает входящие строки, оставляя только знаки препинания на конце
    далее эти символы будут приписаны к словам, поменянными местами
    """
    first_last, second_last = "", ""

    if a[-1] in stop_list: first_last = a[-1]
    if b[-1] in stop_list: second_last = b[-1]

    return first_last, second_last



# ========================================================


"""
меняя местами каждые два слова
"""

text = import_txt()
stop_list = [".", ",", "!", ";", "?", ":", "-", "—", "«", "»", "(", ")", "..."]

replaced_text = replace_words()

print(*text)
print(*replaced_text)


