# Name: Yao Kuvodu
# Assignment : Numerology Inheritance
# Reflection:
#
# I liked displaying the results through properties instead of getter calls.
# What I struggled with:
# I struggled with remembering that property access does not use parentheses.
# How decoration works and helps programmers:
# The @property decorator lets a method be accessed like an attribute.
# It makes the calls easier to read while the class controls the result.
# Two things I learned:
# 1. How to import and create an object from a child class.
# 2. How to read inherited results and a new description through properties.

from NumerologyLifePathDetails import NumerologyLifePathDetails

# MAIN FUNCTION
def main():

#  1. No Empty name
    while True:
        sNameYK = input("Enter your birth name: ").strip()

        if sNameYK != "":
            break

        print("Name can not be empty.")
        print()

#  2. Date format and its eight digits check

    while True:

        sDOBYK = input("Enter your birth date (mm-dd-yyyy or mm/dd/yyyy): ").strip()

        bValidDateYK = False

        if len(sDOBYK) == 10:
            if sDOBYK[2] in "-/" and sDOBYK[5] == sDOBYK[2]:
                sDateNumbersYK = (sDOBYK[0:2] + sDOBYK[3:5] + sDOBYK[6:10])
                bValidDateYK = True

                for sCharacterYK in sDateNumbersYK:
                    if sCharacterYK not in "0123456789":
                        bValidDateYK = False
        if bValidDateYK:
            break

        print("Enter eight digits in mm-dd-yyyy or mm/dd/yyyy format.")
        print()

#  3. Numerology object
    oNumerologyYK = NumerologyLifePathDetails(sNameYK, sDOBYK)

#   4. OUTPUT

    print()
    print(f"Client Name: {oNumerologyYK.Name}")
    print(f"Client DOB: {oNumerologyYK.Birthdate}")
    print(f"Life Path: {oNumerologyYK.LifePath}")
    print(f"Attitude: {oNumerologyYK.Attitude}")
    print(f"Birthday: {oNumerologyYK.BirthDay}")
    print(f"Personality: {oNumerologyYK.Personality}")
    print(f"Power Name: {oNumerologyYK.PowerName}")
    print(f"Soul: {oNumerologyYK.Soul}")
    print(f"Life Path Description: {oNumerologyYK.LifePathDescription}")

# Run main
if __name__ == "__main__":
    main()

