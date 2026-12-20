# Name: Yao Kuvodu
# Assignment: Code Password Validator
# Reflexion:
#           I like checking password rules with string methods.
#           I like detecting repeating characters without regex.
#           I used one loop to check character types and count repeated in the dictionary.
#           Two things learned:
#           1-Validate a password with loop until it's validate.
#           2-Use a dictionary and lower to count duplicates regardless of case.



def main():
    sNameYK = input("Enter full name such as John Smith: ")
    lNameYK = sNameYK.split()
    sInitialsYK = ""
    for sPartYK in lNameYK:
        sFirstLetterYK = sPartYK[0]
        sCapitalLetterYK = sFirstLetterYK.upper()
        sInitialsYK = sInitialsYK + sCapitalLetterYK
    sInitialsLowerYK = sInitialsYK.lower()
    sSpecialYK = "!@#$%"

    while True:
        print()
        print()
        sPasswordYK = input("Enter new password: ")
        sLowerYK = sPasswordYK.lower()
        bValidYK = True

# Password Length Check

        iLengthYK = len(sPasswordYK)
        if iLengthYK < 8 or iLengthYK > 12:
            print("Password must be between 8 and 12 characters.")
            bValidYK = False

# Password / No Pass or pass check

        bStartsPassYK = sLowerYK.startswith("pass")
        if bStartsPassYK:
            print("Password can't start with Pass")
            bValidYK = False

# Characters check and repeated count in one loop

        bContainUpperYK = False
        bContainLowerYK = False
        bContainDigitYK = False
        bContainSpecialYK = False
        dictCountsYK = {}
        for sCharYK in sPasswordYK:
            if sCharYK.isupper() and "A" <= sCharYK <= "Z":
                bContainUpperYK = True
            if sCharYK.islower() and "a" <= sCharYK <= "z":
                bContainLowerYK = True
            if sCharYK.isdigit() and "0" <= sCharYK <= "9":
                bContainDigitYK = True
            if sCharYK in sSpecialYK:
                bContainSpecialYK = True

            sCountCharYK = sCharYK.lower()
            if sCountCharYK not in dictCountsYK:
                dictCountsYK[sCountCharYK] = 1
            else:
                iOldCountYK = dictCountsYK[sCountCharYK]
                dictCountsYK[sCountCharYK] = iOldCountYK + 1

        if not bContainUpperYK:
            print("Password must contain at least 1 uppercase letter.")
            bValidYK = False
        if not bContainLowerYK:
            print("Password must contain at least 1 lower case.")
            bValidYK = False
        if not bContainDigitYK:
            print("Password must contain at least 1 number.")
            bValidYK = False
        if not bContainSpecialYK:
            print("Password must contain at least 1 of these special characters: ! @ # $ %")
            bValidYK = False

# No user's initials in the password

        iInitialPositionYK = sLowerYK.find(sInitialsLowerYK)
        if iInitialPositionYK != -1:
            print("Password must not contain user initials.")
            bValidYK = False

# Check for repeated characters

        bRepeatYK =False
        for sCharYK, iCountYK in dictCountsYK.items():
            if iCountYK > 1:
                if not bRepeatYK:
                    print("There characters appear more than once:")
                    bRepeatYK = True
                print(f"{sCharYK}: {iCountYK} times")

        if bRepeatYK:
            bValidYK = False

# Output / Password valid

        if bValidYK:
            print("Password is valid and OK to use.")
            break

main()


