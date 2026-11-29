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

    
