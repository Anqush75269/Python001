#Welcome to my python learning journey. We start with assigning variables(strings, integer, float, boolean)
# no ""/'' for integers. they make it a string
#Float: number with a decimal
#boolean: true/false
#Strings
First_Name = "Alice"
Statement = "How are you?"
print(f"Hello {First_Name}. {Statement}")
#Integers
Age = 15
Money = 100
num_of_books = 2
print(f"She is {Age} years old.")
print(f"She is at the Supermarket. She has {Money} Euros in her wallet.")
print(f"She is buying {num_of_books} books")
# Float
price_of_book = 29.99
print(f"She sees that one book is {price_of_book} Euros.")
#Boolean
is_student = True
if is_student:
    print(f"She is a student")
else :
    print(f"She is not a student")
is_online = input("Is she online? (Y/N): ")
if is_online == "Y":
    print(f"She is online")
else:
    print(f"She is not online")