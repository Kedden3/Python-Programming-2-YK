# Name: Yao Kuvodu
# Assignment: GUI
# Reflection:

#           1.I liked using input fields, buttons, and a results area instead
#           of typing information and reading results in the console.

#           2.I struggled with understanding the role of each file and how
#           the GUI would use my existing Numerology calculations.
#
#           3.I chose Numerology because I could use two input fields for
#           the name and birthdate, then display its six calculated results.
#
#           4.Two things I learned:

#           1. How a button uses a callback method to perform an action.
#           2. How StringVar updates the text displayed in a Label.


import tkinter
import tkinter.messagebox
from NumerologyYK import Numerology


class NumerologyGUI:

    def __init__(self):

# 1. MAIN WINDOW
        self.oWindowYK = tkinter.Tk()
        self.oWindowYK.title("Numerology - Yao Kuvodu")

# 2. CREATE  FRAMES
        self.frmNameYK = tkinter.Frame(self.oWindowYK)
        self.frmDateYK = tkinter.Frame(self.oWindowYK)
        self.frmResultsYK = tkinter.Frame(self.oWindowYK)
        self.frmButtonsYK = tkinter.Frame(self.oWindowYK)

# 3. CREATE NAME INPUT
        self.lblNameYK = tkinter.Label(
            self.frmNameYK,
            text="Birth Name:",
            width=16,
            anchor="w"
        )
        self.txtNameYK = tkinter.Entry(self.frmNameYK, width=30)

        self.lblNameYK.pack(side="left")
        self.txtNameYK.pack(side="left")

# 4. CREATE DATE INPUT
        self.lblDateYK = tkinter.Label(
            self.frmDateYK,
            text="Birth Date:",
            width=16,
            anchor="w"
        )
        self.txtDateYK = tkinter.Entry(self.frmDateYK, width=30)
        self.lblDateFormatYK = tkinter.Label(
            self.frmDateYK,
            text="mm-dd-yyyy or mm/dd/yyyy"
        )

        self.lblDateYK.pack(side="left")
        self.txtDateYK.pack(side="left")
        self.lblDateFormatYK.pack(side="left", padx=10)

# 5. CREATE RESULTS DISPLAY
        self.oResultsYK = tkinter.StringVar()
        self.oResultsYK.set("")

        self.lblResultsTitleYK = tkinter.Label(
            self.frmResultsYK,
            text="Numerology Results"
        )
        self.lblResultsYK = tkinter.Label(
            self.frmResultsYK,
            textvariable=self.oResultsYK,
            width=48,
            height=9,
            justify="left",
            anchor="nw",
            relief="sunken"
        )

        self.lblResultsTitleYK.pack()
        self.lblResultsYK.pack()

# 6. CREATE THE THREE REQUIRED BUTTONS
        self.btnCalculateYK = tkinter.Button(
            self.frmButtonsYK,
            text="Calculate",
            command=self.Calculate,
            width=12
        )
        self.btnClearYK = tkinter.Button(
            self.frmButtonsYK,
            text="Clear",
            command=self.Clear,
            width=12
        )
        self.btnExitYK = tkinter.Button(
            self.frmButtonsYK,
            text="Exit",
            command=self.oWindowYK.destroy,
            width=12
        )

        self.btnCalculateYK.pack(side="left", padx=5)
        self.btnClearYK.pack(side="left", padx=5)
        self.btnExitYK.pack(side="left", padx=5)

# 7. DISPLAY THE FRAMES AND START THE INTERFACE
        self.frmNameYK.pack(padx=10, pady=5, anchor="w")
        self.frmDateYK.pack(padx=10, pady=5, anchor="w")
        self.frmResultsYK.pack(padx=10, pady=10)
        self.frmButtonsYK.pack(padx=10, pady=10)

        tkinter.mainloop()

# 8. READ AND VALIDATE THE INPUTS
    def Calculate(self):
        self.oResultsYK.set("")

        sNameYK = self.txtNameYK.get().strip()
        sDOBYK = self.txtDateYK.get().strip()

        if sNameYK == "":
            tkinter.messagebox.showinfo(
                "Input Error",
                "Name cannot be empty."
            )
            return

        bValidDateYK = False

        if len(sDOBYK) == 10:
            if sDOBYK[2] in "-/" and sDOBYK[5] == sDOBYK[2]:
                sDateNumbersYK = (
                    sDOBYK[0:2] + sDOBYK[3:5] + sDOBYK[6:10]
                )
                bValidDateYK = True

                for sCharacterYK in sDateNumbersYK:
                    if sCharacterYK not in "0123456789":
                        bValidDateYK = False

        if not bValidDateYK:
            tkinter.messagebox.showinfo(
                "Input Error",
                "Enter eight digits in mm-dd-yyyy or mm/dd/yyyy format."
            )
            return

# 9. CREATE THE NUMEROLOGY OBJECT
        oNumerologyYK = Numerology(sNameYK, sDOBYK)

# 10. BUILD AND DISPLAY THE RESULTS
        sResultsYK = f"Client Name: {oNumerologyYK.getName()}\n"
        sResultsYK = sResultsYK + f"Client DOB: {oNumerologyYK.getBirthdate()}\n"
        sResultsYK = sResultsYK + f"Life Path: {oNumerologyYK.getLifePath()}\n"
        sResultsYK = sResultsYK + f"Attitude: {oNumerologyYK.getAttitude()}\n"
        sResultsYK = sResultsYK + f"Birthday: {oNumerologyYK.getBirthDay()}\n"
        sResultsYK = sResultsYK + f"Personality: {oNumerologyYK.getPersonality()}\n"
        sResultsYK = sResultsYK + f"Power Name: {oNumerologyYK.getPowerName()}\n"
        sResultsYK = sResultsYK + f"Soul: {oNumerologyYK.getSoul()}"

        self.oResultsYK.set(sResultsYK)

# 11. CLEAR THE INPUT AND RESULTS

    def Clear(self):
        self.txtNameYK.delete(0, tkinter.END)
        self.txtDateYK.delete(0, tkinter.END)
        self.oResultsYK.set("")


# 12. RUN THE PROGRAM
def main():
    oNumerologyGUIYK = NumerologyGUI()


if __name__ == "__main__":
    main()
