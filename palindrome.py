def is_palindrome(s):
    return s == s[::-1]

s = input("Enter a string: ")

if is_palindrome(s):
    print("It is a palindrome")
else:
    print("It is not a palindrome")