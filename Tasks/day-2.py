
def calculate_way(text: str)-> int:
    colors = 'roygbv'
    current_color = 'r'
    path_length = 0
    iter = 0
    for color in text:
        if color == current_color:
            path_length += 6
        else:
            current_color_index = colors.index(current_color)
            color_index = colors.index(color)
            path_length += (color_index - current_color_index) % 6

            current_color = color
        iter += 1

    return path_length


def find_longest_path(text: str)-> str:
    colors = 'rvbgyo'
    final_text = ''
    apperances = {
        'r' : 0,
        'o': 0,
        'y': 0,
        'g': 0,
        'b': 0,
        'v': 0
    }
    for color in text:
        apperances[color] += 1
    for letter in colors:
        final_text += apperances[letter] * letter
    return final_text

def main():

    with open('./day-2-input.txt') as file:
        text = file.read()
        file.close()

    # # text1 = 'roygbv'
    # # text2 = 'vbgyor'
    # # text3 = 'vvvvvv'
    # # print(calculate_way(text1))
    # # print(calculate_way(text2))
    # # print(calculate_way(text3))

    print(calculate_way(text))
    text_converted = find_longest_path(text)
    print(calculate_way(text_converted))


if __name__ == '__main__':
    main()
