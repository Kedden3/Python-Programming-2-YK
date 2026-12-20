# Name: Yao Kuvodu
# Assignment: Inter Planetary Weights Calculator Using Dictionaries and Pickles
# Reflection:
#           1. I liked using one dictionary for the nine planets instead of nine separate variables.
#           2. I had difficulty handling the first launch when the .db file did not exist yet, using try/except.
#           3. I enjoyed using dictionaries and pickle because they helped me organize, save, and reload the
#           planetary weight information. I also learned how the history dictionary can contain
#           a separate weight dictionary for each person.

#           4.  Two things learned:
#            A) How to save and reload a complete dictionary with pickle.dump and pickle.load.

#            B) I learned how to use .items() to calculate all the weights in a single loop.


import pickle

# 1. Gravity Factors dictionary

DICT_GRAVITY_YK = {
     'Mercury' : 0.38,
     'Venus' : 0.91,
     'Our Moon' : 0.165,
     'Mars' : 0.38,
     'Jupiter' : 2.34,
     'Saturn' : 0.93,
     'Uranus' : 0.92,
     'Neptune' : 1.12,
     'Pluto' : 0.066
}

def main():
    sFileName_YK = "YKPlanetaryWeights.db"
    try:
        with open(sFileName_YK, 'rb') as fileIn_YK:
            dictPlanetHistory_YK = pickle.load(fileIn_YK)
    except FileNotFoundError:
        dictPlanetHistory_YK = {}

    sAnswer_YK = input("Would you like to see the history y/n: ")
    if sAnswer_YK.lower() == 'y':
        for sKey_YK, dictVal_YK in dictPlanetHistory_YK.items():
            print(f"{sKey_YK}, here are your weights on our Solar System's planets.")
            for sPlanet_YK, fWeight_YK in dictVal_YK.items():
                print(f"Weight on {sPlanet_YK:10s}: {fWeight_YK:10.2f}")

# 2.User Input and Validation
    while True:

        sName_YK = input("What is your name (enter key to quit): ")
        if sName_YK == "":
            break

        sNameNorm_YK = sName_YK.title()
        sNameLower_YK = sName_YK.lower()

        bFound_YK = False
        for sExist_YK in dictPlanetHistory_YK:
            if sExist_YK.lower() == sNameLower_YK:
                bFound_YK = True
                break
        if bFound_YK:
            print(f"{sNameNorm_YK} is already in the history file. Enter a unique name.")
            continue

        while True:
            sInput_YK = input("What is your weight: ")
            try:
                fEarthWeight_YK = float(sInput_YK)
                break
            except ValueError:
                print("Invalid input, enter a number.")

# 3.Calculation and Output

        dictPersonWeights_YK ={}
        print(f"{sNameNorm_YK}, here are your weights on our Solar System's planets.")

        for sPlanet_YK, fFactor_YK in DICT_GRAVITY_YK.items():
            fWeight_YK = fEarthWeight_YK * fFactor_YK
            dictPersonWeights_YK[sPlanet_YK] = fWeight_YK
            print(f"Weight on {sPlanet_YK:10s}: {fWeight_YK:10.2f}")


        dictPlanetHistory_YK[sNameNorm_YK] = dictPersonWeights_YK

    with open(sFileName_YK, 'wb') as fileOut_YK:
        pickle.dump(dictPlanetHistory_YK, fileOut_YK)

if __name__ == "__main__":
    main()