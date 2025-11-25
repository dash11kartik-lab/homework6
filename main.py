character=input("enter the character you want to find the ascii of: ")
if len(character)==1:
    ascii_value = ord(character)
    print(f"The ASCII value of {character} is {ascii_value}")
else:
    print("length must be 1 character")