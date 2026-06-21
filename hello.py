name = input("Enter your name: ")  # Ask user for their name and store it in a variable called name
name=name.strip().title() # Remove any leading/trailing whitespace, convert the name to title case, and remove any spaces within the name
first, Last = name.split(" ")
print(f"hello, {first}")  # Print a greeting message that includes the user's name

'''def hello(to="World"):  # Define a function called hello that takes an optional parameter called to with a default value of "World"
    print(f"Hello, {to}!")  # Print a greeting message that includes the user's name


name=input("Enter your name: ")  # Ask user for their name and store it in a variable called name
hello(name)'''