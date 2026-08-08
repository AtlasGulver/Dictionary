math = int(input("Enter your Math grade: "))
turkish = int(input("Enter your Turkish grade: "))
science = int(input("Enter your Science grade: "))
social = int(input("Enter your Social Studies grade: "))
history = int(input("Enter your History grade: "))
geography = int(input("Enter your Geography grade: "))
english = int(input("Enter your English grade: "))
chemistry = int(input("Enter your Chemistry grade: "))
physics = int(input("Enter your Physics grade: "))
art = int(input("Enter your Art grade: "))
music = int(input("Enter your Music grade: "))
biology = int(input("Enter your Biology grade: "))

average = (math + turkish + science + social + history + geography + english + chemistry + physics + art + music + biology) / 12

if average >= 99:
    print("Your average: {}\nYou earned a Certificate of Honor. Congratulations! You're amazing!".format(average))

elif average >= 85:
    print("Your average: {}\nYou earned a Certificate of Excellence. Congratulations!".format(average))

elif average >= 70:
    print("Your average: {}\nYou earned a Certificate of Achievement. Study harder and get an Excellence Certificate next time!".format(average))

elif average >= 50:
    print("Your average: {}\nYou passed. Don't let this happen again, okay? At least get an Achievement Certificate next time!".format(average))

else:
    print("Your average: {}\nCome onnnnn, go study, you lazybones!".format(average))
