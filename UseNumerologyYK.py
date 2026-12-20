# Name: Yao Kuvodu
# Assignment: Use Numerology

from NumerologyYK import Numerology

# Main Function

def main():

#  1. No Empty name
    while True:
        sNameYK = input("Enter your birth name: ").strip()

        if sNameYK != "":
            break

        print("Name can not be empty.")
        print()

#  2. Data format and its eight digits check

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
    oNumerologyYK = Numerology(sNameYK, sDOBYK)

#   4. OUTPUT

    print()
    print(f"Client Name: {oNumerologyYK.getName()}")
    print(f"Client DOB: {oNumerologyYK.getBirthdate()}")
    print(f"Life Path: {oNumerologyYK.getLifePath()}")
    print(f"Attitude: {oNumerologyYK.getAttitude()}")
    print(f"Birthday: {oNumerologyYK.getBirthDay()}")
    print(f"Personality: {oNumerologyYK.getPersonality()}")
    print(f"Power Name: {oNumerologyYK.getPowerName()}")
    print(f"Soul: {oNumerologyYK.getSoul()}")

# Run main
if __name__ == "__main__":
    main()

