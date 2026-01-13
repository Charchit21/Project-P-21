def binary_to_decimal(binary):
    """
    Converts a binary number to its decimal equivalent.
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    decimal = 0
    power = 0

    
    for digit in reversed(binary):
        if digit == '1':
            decimal += 2 ** power
        power += 1

    return decimal



if __name__ == "__main__":
    binary_number = input("Enter a binary number: ")

    for digit in binary_number:
        if digit not in ('0', '1'):
            print("Invalid binary number!")
            exit()

    decimal_number = binary_to_decimal(binary_number)

    print("\nBinary Number:", binary_number)
    print("Decimal Equivalent:", decimal_number)
