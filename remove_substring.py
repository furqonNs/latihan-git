def remove_first_occurrence(text, search_string):
    return text.replace(search_string, "", 1)

if __name__ == "__main__":
    string = "Hello world"
    search = "ell"
    print(remove_first_occurrence(string, search))