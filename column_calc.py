def main():

    alphabet = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]

    column = input("Letter or number: ").upper()

    if len(column) == 0:
        print("No letter input")
    elif column.isalpha():
        print(to_number(column, alphabet))
    elif column.isnumeric():
        print(to_letter(int(column), alphabet))

def to_number(column, alphabet):
    if len(column) == 1:
        return(alphabet.index(column) + 1)
    elif len(column) == 2:
        letter1 = alphabet.index(column[0]) + 1
        letter2 = alphabet.index(column[1]) + 1

        return((letter1 * 26) + letter2)

def to_letter(column, alphabet):
    if column <= 26:
        return(alphabet[column-1])
    else:
        letter1 = alphabet[(column // 26) -1]
        letter2 = alphabet[(column % 26) -1]
        return(f"{letter1}{letter2}")
        
    

if __name__ == "__main__":
    main()