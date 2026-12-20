# Name: Yao Kuvodu
# Assignment: NumerologyGUI
# Reflection:
#           I liked keeping the different calculations together in one class.
#           I struggled with reducing a number when it needed more than one step.
#           I could rewrite Planetary Weights with a class that stores a person's
#           Earth weight and calculates the weight on each planet.
#
#           4.  Two things learned:
#            A)I have learned how to use public methods to get results from an object.
#            B)I have learned how to reuse private methods for different calculations.


class Numerology:

#  1. Store name and date of birth
    def __init__(self,sNameYK, sDOBYK):
        self.__sNameYK = sNameYK.upper()
        self.__sDOBYK = sDOBYK

#   2. Life Path Number Calculation

        sDateNumbersYK = sDOBYK.replace("-", "")
        sDateNumbersYK = sDateNumbersYK.replace("/", "")

        iLifePathTotalYK = 0

        for sDigitYK in sDateNumbersYK:
            iDigitYK = int(sDigitYK)
            iLifePathTotalYK = iLifePathTotalYK + iDigitYK


        self.__iLifePathYK = self.__reduceNumber(iLifePathTotalYK)

#  3. Calculate the birthday Number

        sDayYK = sDOBYK[3:5]
        iDayYK = int(sDayYK)

        self.__iBirthDayYK  = self.__reduceNumber(iDayYK)

#  4. Attitude Number Calculation

        sMonthYK = sDOBYK[0:2]
        iMonthYK = int(sMonthYK)

        iAttitudeTotalYK = iMonthYK + iDayYK
        self.__iAttitudeYK = self.__reduceNumber(iAttitudeTotalYK)

#  5. Calculation of the soul and the personality numbers

        iSoulTotalYK = 0
        iPersonalityTotalYK = 0

        for sLetterYK in self.__sNameYK:
            iLetterValueYK = self.__getLetterValue(sLetterYK)

            if sLetterYK in "AEIOU":
                iSoulTotalYK = iSoulTotalYK + iLetterValueYK
            else:
                iPersonalityTotalYK = (
                    iPersonalityTotalYK + iLetterValueYK
                )

        self.__iSoulYK = self.__reduceNumber(iSoulTotalYK)
        self.__iPersonalityYK = self.__reduceNumber(iPersonalityTotalYK)

#  6. Power Name number calculation

        iPowerNameTotalYK = self.__iSoulYK + self.__iPersonalityYK
        self.__iPowerNameYK = self.__reduceNumber(iPowerNameTotalYK)

#   Reduce a number to one digit
    def __reduceNumber(self, iNumberYK):
        while iNumberYK > 9:
            iTotalYK = 0
            sNumberYK = str(iNumberYK)

            for sDigitYK in sNumberYK:
                iDigitYK = int(sDigitYK)
                iTotalYK = iTotalYK +iDigitYK

            iNumberYK = iTotalYK

        return iNumberYK

#  Convert a letter to its number
    def __getLetterValue(self, sLetterYK):
        if sLetterYK in "AJS":
            iValueYK = 1
        elif sLetterYK in "BKT":
            iValueYK = 2
        elif sLetterYK in "CLU":
            iValueYK = 3
        elif sLetterYK in "DMV":
            iValueYK = 4
        elif sLetterYK in "ENW":
            iValueYK = 5
        elif sLetterYK in "FOX":
            iValueYK = 6
        elif sLetterYK in "GPY":
            iValueYK = 7
        elif sLetterYK in "HQZ":
            iValueYK = 8
        elif sLetterYK in "IR":
            iValueYK = 9
        else:
            iValueYK = 0

        return iValueYK

#   Return Stored information and Results

    def getName(self):
        return self.__sNameYK
    def getBirthdate(self):
        return self.__sDOBYK
    def getAttitude(self):
        return self.__iAttitudeYK
    def getBirthDay(self):
        return self.__iBirthDayYK
    def getLifePath(self):
        return self.__iLifePathYK
    def getPersonality(self):
        return self.__iPersonalityYK
    def getPowerName(self):
        return self.__iPowerNameYK
    def getSoul(self):
        return self.__iSoulYK

