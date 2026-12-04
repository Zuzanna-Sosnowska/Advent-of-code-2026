
def test_case():
    text = [
        "rgbrgbrgbr",
        "?rv",
        "o??v???y",
        "??bg?v??",
        "??b?????",
        "???",
    ]

    for i in range(len(text)):
        text[i] = list(text[i])

    print(number_of_instructions_in_total(text))


def number_of_instructions_for_barcode(code: list):
    number_of_instructions = 1
    signs = code[:number_of_instructions]
    while number_of_instructions <= len(code):
        instruction = signs
        flag = True
        current_sign_idx = 0
        for i in range(number_of_instructions, len(code)):
            letter = code[i]
            if instruction[current_sign_idx % number_of_instructions] == '?' and letter != '?':
                instruction[current_sign_idx % number_of_instructions] = letter
            if letter != instruction[current_sign_idx % number_of_instructions] and letter != '?':
                flag = False
                break
            else:
                current_sign_idx += 1
        if flag:
            return number_of_instructions

        number_of_instructions += 1
        signs = code[:number_of_instructions]

    return number_of_instructions


def number_of_instructions_in_total(barcodes):
    total_number_of_instructions = 0
    for code in barcodes:
        total_number_of_instructions += number_of_instructions_for_barcode(code)
    return total_number_of_instructions


def main():
    with open('./day-4-input.txt') as file:
        barcodes = file.read().splitlines()
        file.close()

    for i in range(len(barcodes)):
        barcodes[i] = list(barcodes[i])

    long_barcode = [letter for code in barcodes for letter in code]

    # print(number_of_instructions_in_total(barcodes))
    print(number_of_instructions_for_barcode(long_barcode))

if __name__ == '__main__':
    main()
    # test_case()