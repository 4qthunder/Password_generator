import random 



char = [
    'a','b','c','d','e','f','g','h','i','j','k','l','m',
    'n','o','p','q','r','s','t','u','v','w','x','y','z',
    'A','B','C','D','E','F','G','H','I','J','K','L','M',
    'N','O','P','Q','R','S','T','U','V','W','X','Y','Z'
]

numbers = ['0','1','2','3','4','5','6','7','8','9']

symbols = [
    '!', '@', '#', '$', '%', '^', '&', '*',
    '(', ')', '-', '_', '=', '+',
    '[', ']', '{', '}', '\\', '|',
    ';', ':', "'", '"',
    ',', '.', '<', '>', '/', '?',
    '`', '~'
]

password_list = []
read_letters= int(input("How many no. of letters do you want?"))
read_numbers= int(input("How many no. of numbers do u want?"))
read_symbols = int(input("How many symbols do u want?"))

for i in range (0, read_letters):
    password_list.append(random.choice(char))

for i in range (0, read_numbers):
    password_list.append(random. choice(numbers))

for i in range (0, read_symbols):
    password_list.append(random.choice(symbols))

random.shuffle(password_list)
print(password_list)

password = "".join(password_list)

print(f"Your password is {password}")




