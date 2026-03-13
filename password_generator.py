import random #This is import python's random modules.it allows user to enter random elements.
import string #This is import Python's string modules it allow predefined characters like letters,digits,special characters .
length = int(input("Enter Password length :")) #its the length of the password. Which is show to the users.
characters = string.ascii_letters + string.digits + string.punctuation # string.ascii_letters it contains a-z and A-Z, string.digit it contains 0-9 ,string.punctuation contains !"#$%&'()*+,-./:;<=>?@[\]^_`{|}~
# and this becomes a characters pool
Password = "" #Creates an empty string.
# We will add characters to this string one by one.
for i in range(length): #Here is the for loop if the user entered length 8 so the loop runs 8 times.
    Password += random.choice(characters)# Randomly selects one character from the charachters  string. And the (+=) means to add the and store.
print("Generated Password:",Password)  #This prints the final password.