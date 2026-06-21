def main():
    sentence = str(input("Enter a statement: "))
    sentence = convert(sentence)
    print(sentence)

def convert(statement=":)"):
    statement = statement.replace(":)", "😊").replace(":(", "😢")
    return statement

main()