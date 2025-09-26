try:
    num = int(input("Enter an number: "))
    print(num)

except ValueError as ex:
    print("Exception: ", ex)


print("I am outside Try block")