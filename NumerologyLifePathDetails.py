# Name: Yao Kuvodu
# Assignment: Numerology Life Path Details
# Reflection:
#           I liked adding a new feature by using the class I had already written.
#           I struggled with calling the parent constructor and using properties.
# How decoration works and helps programmers:
#           The @property decorator lets me read a method's result like an attribute.
#           The method still controls how the result is returned.
# Two things I learned:
#           1. How to initialize the parent part of a child object with super().
#           2. How to use a dictionary to select a description from a number.

from NumerologyYK import Numerology

class NumerologyLifePathDetails(Numerology):

# 1. INITIALIZATION OF THE PARENT CLASS
    def __init__(self, sNameYK, sDOBYK):
        super().__init__(sNameYK, sDOBYK)

# 2. STORING THE LIFE PATH DESCRIPTIONS
        self.__dictLifePathDescriptionsYK = {
            1: "The Independent: Wants to work/think for themselves",
            2: "The Mediator: Avoids conflict and wants love and harmony",
            3: "The Performer: Likes music, art and to perform or get attention",
            4: "The Teacher/Truth Seeker: Is meant to be a teacher or mentor and is truthful",
            5: "The Adventurer: Likes to travel and meet others, often a extrovert",
            6: "The Inner Child: Is meant to be a parent and/or one that is young at heart",
            7: "The Naturalist: Enjoy nature and water and alternative life paths, open to spirituality",
            8: "The Executive: Gravitates to money and power",
            9: "The Humanitarian: Helps others and/or experiences pain and learns the hard way"
        }

# 3. RETURN THE INFORMATION THROUGH PROPERTIES
    @property
    def Name(self):
        sNameYK = super().getName()
        return sNameYK

    @property
    def Birthdate(self):
        sDOBYK = super().getBirthdate()
        return sDOBYK

    @property
    def Attitude(self):
        iAttitudeYK = super().getAttitude()
        return iAttitudeYK

    @property
    def BirthDay(self):
        iBirthDayYK = super().getBirthDay()
        return iBirthDayYK

    @property
    def LifePath(self):
        iLifePathYK = super().getLifePath()
        return iLifePathYK

    @property
    def Personality(self):
        iPersonalityYK = super().getPersonality()
        return iPersonalityYK

    @property
    def PowerName(self):
        iPowerNameYK = super().getPowerName()
        return iPowerNameYK

    @property
    def Soul(self):
        iSoulYK = super().getSoul()
        return iSoulYK

# 4. FINDING THE DESCRIPTION USING THE PARENT'S LIFE PATH NUMBER
    def getLifePathDescription(self):
        iLifePathYK = super().getLifePath()
        sDescriptionYK = self.__dictLifePathDescriptionsYK[iLifePathYK]
        return sDescriptionYK

# 5. EXPOSE THE DESCRIPTION AS A PROPERTY
    @property
    def LifePathDescription(self):
        sDescriptionYK = self.getLifePathDescription()
        return sDescriptionYK
