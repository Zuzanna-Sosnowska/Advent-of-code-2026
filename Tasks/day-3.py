import numpy as np


def calculate_number_of_squares(forest_grid)-> int:
    number_of_squares = 0

    for i in range(len(forest_grid)):
        row = forest_grid[i]
        j = 0
        while j < len(row):
            if row[j] == 1:
                squares = []
                for k in range(j+1, len(row)):
                    if row[k] == 1:
                        squares.append(k-j)
                for r in squares:
                    if i+r < len(forest_grid) and forest_grid[i+r][j] == forest_grid[i+r][j+r] == 1:
                        number_of_squares += 1
                        # print((i, j), (i, j+r), (i+r, j), (i+r, j+r))
            j += 1

    return number_of_squares


def calculate_number_of_rhombus(forest_grid)-> int:
    number_of_rhombus = 0

    for i in range(len(forest_grid)):
        row = forest_grid[i]
        j = 0
        while j < len(row):
            if row[j] == 1:
                rhombus = []
                for k in range(j + 1, len(row)):
                    for p in range(i, len(forest_grid)):
                        if forest_grid[p][k] == 1:
                            rhombus.append((p-i, k-j))
                for a, b in rhombus:
                    if (i + b + a < len(forest_grid) and j - a >= 0 and
                            forest_grid[i + b][j - a] == forest_grid[i + b + a][j - a + b] == 1):
                        number_of_rhombus += 1
                        # print((i, j), (i+a, j+b), (i+b, j-a), (i+a+b, j-b+a))
            j += 1

    return number_of_rhombus


def change_str_matrix_to_binary(matrix):
    return np.array([[1 if ch == '#' else 0 for ch in line] for line in matrix])


def test_cases():
    matrix1 = [
        "#...#",
        ".....",
        ".....",
        ".....",
        "#...#"
    ]

    matrix2 = [
        ".#..#",
        ".....",
        ".....",
        ".#..#",
        "....."
    ]

    matrix3 = [
        ".....",
        ".....",
        ".##..",
        ".##..",
        "....."
    ]

    matrix4 = [
        "#.###",
        ".##.#",
        "##.##",
        ".#.#.",
        ".##.#"
    ]

    matrix5 = [
        "#..#",
        ".##.",
        ".##.",
        "#..#"
    ]

    matrix6 = [
        "#...#",
        ".....",
        "..#.#",
        ".....",
        "#.#.#"

    ]

    matrix7 = [
        "#...#..",
        ".......",
        "..#...#",
        ".......",
        "#...#..",
        ".......",
        "..#...#"
    ]

    matrix8 = [
        ".##..",
        ".##.#",
        ".....",
        "#.##.",
        "..##."
    ]

    matrix9 = [
        "#.#.#",
        ".....",
        "#.#.#",
        ".....",
        "#.#.#"
    ]

    matrix10 = [
        "#####",
        "#####",
        "#####",
        "#####",
        "#####",
    ]

    matrices1 = [matrix1, matrix2, matrix3, matrix4]
    matrices2 = [matrix5, matrix6, matrix7, matrix8]

    for matrix in matrices1:
        matrix = change_str_matrix_to_binary(matrix)
        number_of_squares = calculate_number_of_squares(matrix)
        print(f"Liczba kwadratów drzew: {number_of_squares}.")
        if number_of_squares == 1:
            print("Poprawny wynik \n")

    for matrix in matrices2:
        matrix = change_str_matrix_to_binary(matrix)
        number_of_squares = calculate_number_of_squares(matrix)
        print(f"Liczba kwadratów drzew: {number_of_squares}.")
        if number_of_squares == 2:
            print("Poprawny wynik \n")
        else:
            raise ValueError("Niepoprawna liczba kwadratów!")

    matrix9 = change_str_matrix_to_binary(matrix9)
    number_of_squares = calculate_number_of_squares(matrix9)
    print(f"Liczba kwadratów drzew: {number_of_squares}.")
    if number_of_squares == 5:
        print("Poprawny wynik \n")
    else:
        raise ValueError("Niepoprawna liczba kwadratów!")

    matrix10 = change_str_matrix_to_binary(matrix10)
    number_of_squares = calculate_number_of_squares(matrix10)
    print(f"Liczba kwadratów drzew: {number_of_squares}.")
    if number_of_squares == 30:
        print("Poprawny wynik \n")
    else:
        raise ValueError("Niepoprawna liczba kwadratów!")


def test_cases_pt2():
    matrix1 = [
        "#...#",
        ".....",
        ".....",
        ".....",
        "#...#"
    ]

    matrix2 = [
        ".#...",
        "....#",
        ".....",
        "#....",
        "...#."
    ]

    matrix3 = [
        "..#..",
        ".....",
        "#...#",
        ".....",
        "..#.."
    ]

    matrix4 = [
        "....#..",
        ".......",
        "#......",
        ".......",
        "......#",
        ".......",
        "..#...."
    ]

    matrix5 = [
        "#..#..#",
        ".......",
        ".......",
        "#..#..#",
        ".......",
        ".......",
        "#..#..#"
    ]

    matrix6 = [
        "..#....",
        "....#..",
        ".#....#",
        "...#...",
        "#....#.",
        "..#....",
        "....#.."
    ]

    matrix7 = [
        "#.###",
        ".##.#",
        "##.##",
        ".#.#.",
        ".##.#"
    ]

    matrix8 = [
        "#######",
        "#######",
        "#######",
        "#######",
        "#######",
        "#######",
        "#######"
    ]

    matrices1 = [matrix1, matrix2, matrix3, matrix4]
    matrices6 = [matrix5, matrix6]

    for matrix in matrices1:
        matrix = change_str_matrix_to_binary(matrix)
        number_of_rhombus = calculate_number_of_rhombus(matrix)
        print(f"Liczba rombów drzew: {number_of_rhombus}.")
        if number_of_rhombus == 1:
            print("Poprawny wynik \n")
        else:
            raise ValueError("Niepoprawna liczba rombów!")

    for matrix in matrices6:
        matrix = change_str_matrix_to_binary(matrix)
        number_of_rhombus = calculate_number_of_rhombus(matrix)
        print(f"Liczba rombów drzew: {number_of_rhombus}.")
        if number_of_rhombus == 6:
            print("Poprawny wynik \n")
        else:
            raise ValueError("Niepoprawna liczba rombów!")

    matrix7 = change_str_matrix_to_binary(matrix7)
    number_of_rhombus = calculate_number_of_rhombus(matrix7)
    print(f"Liczba rombów drzew: {number_of_rhombus}.")
    if number_of_rhombus == 5:
        print("Poprawny wynik \n")
    else:
        raise ValueError("Niepoprawna liczba rombów!")

    matrix8 = change_str_matrix_to_binary(matrix8)
    number_of_rhombus = calculate_number_of_rhombus(matrix8)
    print(f"Liczba rombów drzew: {number_of_rhombus}.")
    if number_of_rhombus == 196:
        print("Poprawny wynik \n")
    else:
        raise ValueError("Niepoprawna liczba rombów!")


def main():
    with open('./day-3-input.txt') as file:
        lst = file.read().splitlines()
        file.close()

    lst = change_str_matrix_to_binary(lst)

    print(f"Liczba kwadratów drzew: {calculate_number_of_squares(lst)}")
    print(f"Liczba rombów drzew: {calculate_number_of_rhombus(lst)}")


if __name__ == '__main__':
    # test_cases()
    # test_cases_pt2()
    main()
