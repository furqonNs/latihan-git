def check_palindrome(text):
    clean_text = text.lower().replace(" ", "")
    if clean_text == clean_text[::-1]:
        return "palindrome"
    return "not palindrome"

if __name__ == "__main__":
    print(check_palindrome("madam"))