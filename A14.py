def count_letters_digits(s):
    letters = digits = 0
    
    for c in s:
        letters += c.isalpha()  
        digits += c.isdigit()   

    print(f"Letters: {letters}")
    print(f"Digits: {digits}")

user_input = input("Enter a string: ")
count_letters_digits(user_input)
