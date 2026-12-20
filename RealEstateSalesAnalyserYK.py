# Name: Yao Kuvodu
# Assignment: Lists and Real Estate Analyzer Using Files
# Reflexion:
#           I like using a list and dictionaries to summarize the sales data
#           I did struggle with the CSV files reading, but i have finally found the correct way to do it.
#           I used readlines() to read the file and split() to separate each records.
#           i have use three dictionaries.

# TWO things I learned:

#            I learn how to read data from a CSV file.
#            I learned too how to calculate totals for each dictionary key.


# FUNCTION TO READ CSV FILE

def getDataInput(sFileNameYK):
    with open(sFileNameYK, "r") as fileInputYK:
        listRecordsYK = fileInputYK.readlines()
    return listRecordsYK

# FUNCTION TO CALCULATE MEDIAN

def getMedian(listPricesYK):
    listPricesYK.sort()

    icountYK = len(listPricesYK)
    iMidYK = icountYK // 2
    if icountYK % 2 == 1:
        fMedianYK = float(listPricesYK[iMidYK])
    else:
        fMedianYK = (listPricesYK[iMidYK - 1] + listPricesYK[iMidYK]) / 2.0
    return fMedianYK

# MAIN FUNCTION

def main():

 # CALL getDataInput TO READ ALL RECORDS FROM FILE CSV

    sFileNameYK = "RealEstateData.csv"
    listRecordsYK = getDataInput(sFileNameYK)

    if len(listRecordsYK) == 0:
        return
    # PRICE LIST AND TOTAL DICTIONARIES

    listPricesYK = []
    dictCityTotalsYK = {}
    dictZipTotalsYK = {}
    dictTypeTotalsYK = {}

#READ EACH RECORDS RETURNED BY getDataInput
    for sRecordYK in listRecordsYK:
        sRecordYK = sRecordYK.strip()

        if sRecordYK == "":
            continue
        if sRecordYK.lower().startswith("street,"):
            continue

        listFieldsYK = sRecordYK.split(",")
        if len(listFieldsYK) != 11:
            continue

   # EXTRACT city, Property Type, Zip, and Price

        sCityYK = listFieldsYK[1].strip().title()
        sTypeYK = listFieldsYK[7].strip()
        sZipYK  = listFieldsYK[2].strip()
        sPriceYK = listFieldsYK[8].strip()

        if sCityYK == "" or sTypeYK == "" or sZipYK == "":
            continue

        try:
            fSalesPriceYK = float(sPriceYK)
        except ValueError:
            continue

   # Price TO ADD TO THE LIST

        listPricesYK.append(fSalesPriceYK)

   # ADD THIS PRICE TO CITY TOTAL

        if sCityYK in dictCityTotalsYK:
            dictCityTotalsYK[sCityYK] = ( dictCityTotalsYK[sCityYK] + fSalesPriceYK)
        else:
            dictCityTotalsYK[sCityYK] = fSalesPriceYK

   # ADD THIS PRICE TO ZIP TOTAL

        if sZipYK in dictZipTotalsYK:
            dictZipTotalsYK[sZipYK] = (dictZipTotalsYK[sZipYK] + fSalesPriceYK)
        else:
            dictZipTotalsYK[sZipYK] = fSalesPriceYK

   # ADD THIS PRICE TO THE PROPERTY TYPE TOTAL

        if sTypeYK in dictTypeTotalsYK:
            dictTypeTotalsYK[sTypeYK] = (dictTypeTotalsYK[sTypeYK] + fSalesPriceYK)
        else:
            dictTypeTotalsYK[sTypeYK] = fSalesPriceYK

    if len(listPricesYK) == 0:
        return

# CALCULATE AND DISPLAY, MINIMUM, MAXIMUM, TOTAL, AVERAGE, MEDIAN
    print()
    fMinYK = min(listPricesYK)
    print(f"{'Minimum':<10} {fMinYK:16,.2f}")

    fMaxYK = max(listPricesYK)
    print(f"{'Maximum':<10} {fMaxYK:16,.2f}")

    fTotalYK = sum(listPricesYK)
    print(f"{'Sum':<10} {fTotalYK:16,.2f}")

    fAverageYK = fTotalYK / len(listPricesYK)
    print(f"{'Avg':<10} {fAverageYK:16,.2f}")

    fMedianYK = getMedian(listPricesYK)
    print(f"{'Median':<10} {fMedianYK:16,.2f}")
    print()

# SUMMARY DISPLAY BY CITY, ZIP, PROPERTY TYPE

    print("Summary by city:")
    print()

    for sCityYK, fCityTotalYK in dictCityTotalsYK.items():
        print(f"{sCityYK:<20} {fCityTotalYK:19,.2f}")

    print()


    print("Summary by Zip:")
    print()

    for sZipYK, fZipTotalYK in dictZipTotalsYK.items():
         print(f"{sZipYK:<20} {fZipTotalYK:>19,.2f}")

    print()


    print("Summary by Property Type:")
    print()

    for sTypeYK, fTypeTotalYK in dictTypeTotalsYK.items():
        print(f"{sTypeYK:<20} {fTypeTotalYK:>19,.2f}")

# RUN MAIN
if __name__ == "__main__":
    main()





