attendance = int(input("Enter attendance percentage: "))
assignment = input("Have you submitted the assignment? (yes/no): ")

if attendance >= 75 and assignment == "yes":
    print("Eligible to sit for the exam")
else:
    print("Not eligible to sit for the exam")
    
       