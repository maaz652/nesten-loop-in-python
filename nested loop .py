#take input of a word
string = input("Enter your own word: ")

#take input of a character
char = input("enter your own character: ")

i= 0 
count = 0

#loop will find the occurence of character in the string
while i < len(string):
    if string[i] == char:
        count += 1
    i += 1
print("The character", char, "has occured", count, "times in the word", string)