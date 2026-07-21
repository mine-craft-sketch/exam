medicalCondition = input("Do you have a medical condition?")
if medicalCondition == "Yes" or medicalCondition == "yes":
    print("You are allowed to take the exam")
else:
        attendanceScore = int(input("What is your attendance score"))
 
        if attendanceScore > 75:
            print("You are allowed to take the exam")
        else:
            print("You are not permitted to take the exam")