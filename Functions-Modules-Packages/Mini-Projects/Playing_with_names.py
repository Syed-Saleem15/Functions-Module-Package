import String_module
s=input("Enter a string: ")
print(f"Is palindrome: {String_module.is_palindrome(s)}")
print(f"Number of vowels: {String_module.cnt_vowels(s)}")
print("Letter frequency:")
for letter, count in String_module.frequency_of_letter(s).items():
    print(f"{letter}:{count}")