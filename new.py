def leapyear(year):
    if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
        return "Leap Year"
    else:
        return "Not a Leap Year"
2008
year = int(input("Enter a year: "))
print(year)
print(leapyear(year))