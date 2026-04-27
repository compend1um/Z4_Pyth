
def read_file():
    """
    сплитит по пробелам, сплитит по ;
    заполняет лист данными сотрудников.
    каждый член листа - лист с данными сотрудника.
    """
    list = []
    with open("../sourses/4_3_1.txt", encoding="utf-8") as file:
        for string in file.read().split("\n"):
            string_list = []
            for part in string.split("; "):
                string_list.append(part)
            list.append(string_list)

    return list


def menu_for_sorting():
    print("1. фамилия",
          "2. имя",
          "3. отчество",
          "4. номер телефона",
          "5. почта",
          "6. адрес",
          sep="\n")

    input_ = int(input(":::"))
    return input_ - 1


def print_list_list(list_list):
    for x in list_list:
        for y in x:
            print(y, end=" ")
        print("\n")


def sorting():
    """
    sorting param - получает из справа стоящей функции инт:номер параметра для сортировки.
    это число учитывает индекс(i-1) для вызова по x[sorting_param]

    sorting_main_list - тот же main list, но отсортированный по введенному параметру и
    инлайново задаваемому reverse(убыванию/возрастанию)

    """
    sorting_param = menu_for_sorting()
    sorting_main_list = sorted(main_list, key=lambda x: x[sorting_param],
    reverse=True if input("по убыванию? (y/n/)\n:::") == "y" else False)

    print_list_list(sorting_main_list)
    return None


def select_filtration_type():
    print("\nВыберите вид фильтрации:\n"
          "1. Начинается с...\n"
          "2. Содержит...\n")
    return int(input(":::"))



def menu_filter():
    print("Введите параметр фильтрации:\n\n"
          "1. Фамилия\n"
          "2. Имя\n"
          "3. Отчество\n"
          "4. Номер телефона\n"
          "5. Почта\n"
          "6. Адрес\n")
    select = int(input(":::"))
    return select - 1


def filting():
    """
    param - параметр:инт по которому будет сортироваться (номер столбца).
    это значение учитывает (i-1) для подстановки в x[param]

    result - лист, содержащий листы, каждый из которых принадлежит одному
    из сотрудников. структура как у main-list, но этот - отфильтрованный


    ============ if select == 1: ====================================

    перебирает листы сотрудников (итерируется item)
    если выбранный пользователем критерий ([param]) на срезе [0]
    равен word[0](задается пользователем, является буквой, по которой
    осуществляется фильтрация - в начале слова, или в середине):
    в result добавляется этот сотрудник

    .lower() - позволяет игнорировать капс/строчные буквы, приводя строку
    к нижнему регистру


    ============ if select == 2: ================

    перебирает листы сотрудников (итерируется item)
    если word принадлежит item[param](критерий сотрудника, по которому
    осуществляется фильтрация):
    в result добавляется этот сотрудник
    """

    param = menu_filter()
    select = select_filtration_type()

    result = []

    if select == 1:
        word = input("Введите начало:::")
        for item in main_list:
            if item[param][0].lower() == word[0].lower():
                result.append(item)

    if select == 2:
        word = input("Введите часть слова:::")
        for item in main_list:
            if word.lower() in item[param].lower():
                result.append(item)

    print_list_list(result)
    return None


def menu():
    print(
        "1. показать исходный лист",
        "2. выполнить сортировку",
        "3. выполнить фильтрацию",
        "4. exit",
        sep="\n"
    )
    return None


# ============================================================================

main_list = read_file()

while True:

    menu()
    sel = int(input(":::"))

    if sel == 1: print_list_list(main_list)
    if sel == 2: sorting()
    if sel == 3: filting()
    if sel == 4: break

