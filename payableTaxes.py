titleOfPerson = input("Enter your title (Mr./Mrs./Ms.): ")
firstName = input("Enter your first name: ")
lastName = input("Enter your last name: ")
incomeReported = int(input("Please enter your taxable income: "))

if incomeReported <= 47629:
    payableTax = 0

elif incomeReported <= 47630:
    payableTax = (incomeReported - 47629) * 0.15

elif incomeReported <= 95259:
    payableTax = (incomeReported - 47630) * 0.205 + 47629

elif incomeReported <= 147667:
    payableTax = (incomeReported - 95259) * 0.26 + 52408

elif incomeReported <= 210371:
    payableTax = (incomeReported - 147667) * 0.29 + 62704

else:
    payableTax = (incomeReported - 210371) * 0.33

print(f"{titleOfPerson} {firstName} {lastName}, you have indicated an income for the year 2019 as ${incomeReported}.")
print(f"The amount of taxes calculated to be paid is ${payableTax:.2f}.")