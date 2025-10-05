def integer_to_roman(num):
    """
    Converts an integer (1 to 3999) to a Roman numeral string.
    """
    if not 1 <= num <= 3999:
        return "Input must be an integer between 1 and 3999."

    # Define the values and their corresponding Roman symbols.
    # The order is crucial, starting from the largest and handling subtractive
    # cases (like 900, 400, 90, 40, 9, 4) before their base values.
    roman_map = {
        1000: 'M',
        900: 'CM',
        500: 'D',
        400: 'CD',
        100: 'C',
        90: 'XC',
        50: 'L',
        40: 'XL',
        10: 'X',
        9: 'IX',
        5: 'V',
        4: 'IV',
        1: 'I'
    }

    roman_numeral = ""
    # Iterate through the map from largest value to smallest
    for value, symbol in roman_map.items():
        # Check how many times the current value fits into the number
        while num >= value:
            # Append the symbol to the result string
            roman_numeral += symbol
            # Subtract the value from the number
            num -= value
            
    return roman_numeral



number1 = 1994
number2 = 58
number3 = 40

print(f"The Roman numeral for {number1} is: {integer_to_roman(number1)}")
print(f"The Roman numeral for {number2} is: {integer_to_roman(number2)}")
print(f"The Roman numeral for {number3} is: {integer_to_roman(number3)}")
print(f"The Roman numeral for {3} is: {integer_to_roman(3)}")

print(f"The Roman numeral for {4000} is: {integer_to_roman(4000)}")