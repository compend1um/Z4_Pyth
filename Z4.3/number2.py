

def read_file():
    """
    all-text - строка, содержащая текст целиком
    """
    with open("../sourses/4_3_2.txt", encoding="utf-8") as file:
        all_text = str(file.read())

    return all_text


def input_key():
    print("введите ключевое слово")
    key:str = input(":::")

    return key


def print_dict(dict):
    for key, vals in dict.items():
        print(f"{key} ~ {vals}")


def generate_dict():
    """
    keyword STR- слово, для которого ищутся однокоренные

    now_word:str = строка, в процессе итерации заполняющаяся символами слова.
    сбрасывается при итарации пробела.
    если нов_ворд содержит кейворд => найдено однокоренное слово

    cnt_all_symbs = считает общее количество символов
    first_symb_now_word = хранит первый символ слова, которое сейчас проходит итерацию

    dict = {} результирующий словарь
    кейворд : [первые символы однокоренных слов]

    """

    keyword = input_key()
    now_word:str = ""
    cnt_all_symbs = 0
    first_symb_now_word = 1
    dict = {}

    for x in all_text:

        cnt_all_symbs += 1
        if x != " ":
            # по букве добавляется во временное хранилище текущего слова
            now_word += x
        else:
            # слово сформировалось
            if keyword in now_word:
                if keyword in dict: # существует ли уже это ключ в словаре?
                    dict[keyword].append(first_symb_now_word)
                else:
                    dict[keyword] = [first_symb_now_word]

                first_symb_now_word = cnt_all_symbs + 1
                now_word = ""
            else:
                first_symb_now_word = cnt_all_symbs + 1
                now_word = ""

    print_dict(dict)
    return None


# ================================================
# stop_list = [".", ",", "!", ";", "?", ":", "-", "—", "«", "»", "(", ")", "..."]

all_text = read_file()

generate_dict()

