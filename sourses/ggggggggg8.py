def read_file():
    with open("../sourses/4_3_8.txt", encoding="utf-8") as file:
        all_text = file.read()
    return all_text


def tags_dict():
    result = {}
    current_tag = ""
    start_pos = 0
    inside_tag = False

    for i in range(len(all_text)):
        x = all_text[i]

        if x == "<":
            inside_tag = True
            current_tag = ""
            start_pos = i + 1

        if inside_tag:
            current_tag += x

        if x == ">" and inside_tag:
            inside_tag = False

            if current_tag[1] != "!":
                is_close = False
                tag_name = ""

                if current_tag[1] == "/":
                    is_close = True
                    j = 2
                else:
                    j = 1

                while j < len(current_tag):
                    if current_tag[j] == " " or current_tag[j] == ">":
                        break
                    tag_name += current_tag[j]
                    j += 1

                if tag_name != "":
                    if tag_name not in result:
                        result[tag_name] = [[], [], 0, len(current_tag)]

                    if is_close == False:
                        result[tag_name][0].append(start_pos)
                        result[tag_name][2] += 1
                    else:
                        result[tag_name][1].append(start_pos)

    final_result = {}

    for key in result:
        final_result[key] = (result[key][0], result[key][1], result[key][2], result[key][3])

    return final_result


def print_dict(data):
    print("\nСловарь тегов:\n")
    for key in data:
        print(f"{key}: {data[key]}")


all_text = read_file()
result = tags_dict()
print_dict(result)