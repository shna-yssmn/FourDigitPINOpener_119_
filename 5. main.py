# Four-Digit Padlock pPIN Opener Simulator
# Microproject 2 Python
# Strategy: Trial and Error

print("     FOUR-DIGIT PADLOCK PIN OPENER SIMULATOR    ")

#1: get the PIN number
pin_number=input("Enter the 4-digit PIN: ")

#2:check the PIN
if len(pin_number)== 4 and pin_number.isdigit():
    #proceed to check the pin_number
    attempts=0
    found=False

    #3: generate all numbers from 0000 to 9999

    for num in range(10000):
        number=f"{num:04d}"
        attempts+=1

        if number==pin_number:
            found=True
            break

    if found:
        print("PIN Found Successfully")
        print("PIN NUMBER :",number)
        print("Number of attempts=",attempts)


else:
    print("INVALID PIN")
    print("Please try again")


#exit the program
