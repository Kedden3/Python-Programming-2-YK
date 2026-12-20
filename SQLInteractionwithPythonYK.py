# Name: Yao Kuvodu
# Assignment : SQL and Python

# Reflection:

#           I liked bringing the information from three files into one report.
#           I had to think about how to avoid adding the same data again.
#
# How I used DDL and DML:
#           DDL sets up the tables. I used CREATE TABLE for the three tables.
#           DML works with the data. I used INSERT to add the file records.
#
# How the joins work:
#           I joined Employee and Pay with EmployeeID to get each person's pay.
#           Then I joined Pay and SocialSecurityMin with Year to get the minimum.
#
# Two things I learned:
#           1. How to join three tables using their matching columns.
#           2. How to check a table before adding the file records.

import sqlite3


def main():
    # Part 1: Open the database.
    oConnectionYK = sqlite3.connect("RetirementYK.db")
    oCursorYK = oConnectionYK.cursor()

    # Make the three tables.
    oCursorYK.execute("""
        CREATE TABLE IF NOT EXISTS Employee (
            EmployeeID INTEGER PRIMARY KEY,
            Name TEXT
        )
    """)

    oCursorYK.execute("""
        CREATE TABLE IF NOT EXISTS Pay (
            EmployeeID INTEGER,
            Year INTEGER,
            Earnings REAL,
            PRIMARY KEY (EmployeeID, Year)
        )
    """)

    oCursorYK.execute("""
        CREATE TABLE IF NOT EXISTS SocialSecurityMin (
            Year INTEGER PRIMARY KEY,
            Minimum REAL
        )
    """)

    # Read the employee file if the table is empty.
    oCursorYK.execute("SELECT COUNT(*) FROM Employee")
    iCountYK = oCursorYK.fetchone()[0]

    if iCountYK == 0:
        with open("Employee.txt", "r") as oFileYK:
            oFileYK.readline()

            for sLineYK in oFileYK:
                listFieldsYK = sLineYK.strip().split(",")
                iEmployeeIDYK = int(listFieldsYK[0])
                sNameYK = listFieldsYK[1]

                oCursorYK.execute(
                    "INSERT INTO Employee (EmployeeID, Name) VALUES (?, ?)",
                    (iEmployeeIDYK, sNameYK)
                )

    # Read the pay file if the table is empty.
    oCursorYK.execute("SELECT COUNT(*) FROM Pay")
    iCountYK = oCursorYK.fetchone()[0]

    if iCountYK == 0:
        with open("Pay.txt", "r") as oFileYK:
            oFileYK.readline()

            for sLineYK in oFileYK:
                listFieldsYK = sLineYK.strip().split(",")
                iEmployeeIDYK = int(listFieldsYK[0])
                iYearYK = int(listFieldsYK[1])
                fEarningsYK = float(listFieldsYK[2])

                oCursorYK.execute(
                    """INSERT INTO Pay (EmployeeID, Year, Earnings)
                       VALUES (?, ?, ?)""",
                    (iEmployeeIDYK, iYearYK, fEarningsYK)
                )

    # Read the minimum file if the table is empty.
    oCursorYK.execute("SELECT COUNT(*) FROM SocialSecurityMin")
    iCountYK = oCursorYK.fetchone()[0]

    if iCountYK == 0:
        with open("SocialSecurityMinimum.txt", "r") as oFileYK:
            oFileYK.readline()

            for sLineYK in oFileYK:
                listFieldsYK = sLineYK.strip().split(",")
                iYearYK = int(listFieldsYK[0])
                fMinimumYK = float(listFieldsYK[1])

                oCursorYK.execute(
                    """INSERT INTO SocialSecurityMin (Year, Minimum)
                       VALUES (?, ?)""",
                    (iYearYK, fMinimumYK)
                )

    # Save the data.
    oConnectionYK.commit()

    # Part 2: Join the tables and sort the report.
    oCursorYK.execute("""
        SELECT Employee.Name, Pay.Year, Pay.Earnings,
               SocialSecurityMin.Minimum
        FROM Employee
        INNER JOIN Pay ON Employee.EmployeeID = Pay.EmployeeID
        INNER JOIN SocialSecurityMin ON Pay.Year = SocialSecurityMin.Year
        ORDER BY Employee.Name, Pay.Year
    """)

    listResultsYK = oCursorYK.fetchall()

    # Show the column names.
    print(
        f"{'Employee Name':<20} {'Year':<6} "
        f"{'Earnings':>12} {'Minimum':>12} {'Include':<7}"
    )

    # Check each year and show the result.
    for tupleRecordYK in listResultsYK:
        sNameYK = tupleRecordYK[0]
        iYearYK = tupleRecordYK[1]
        fEarningsYK = tupleRecordYK[2]
        fMinimumYK = tupleRecordYK[3]

        if fEarningsYK >= fMinimumYK:
            sIncludeYK = "Yes"
        else:
            sIncludeYK = "No"

        print(
            f"{sNameYK:<20} {iYearYK:<6} "
            f"{fEarningsYK:>12,.2f} {fMinimumYK:>12,.2f} {sIncludeYK:<7}"
        )

    # Close the database.
    oCursorYK.close()
    oConnectionYK.close()


# Start the program.
if __name__ == "__main__":
    main()
