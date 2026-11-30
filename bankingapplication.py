# balance = 8000



# while True:
#     print("\n----- BANK MENU -----")
#     print("1. Deposit")
#     print("2. Withdraw")
#     print("3. Show Balance")
#     print("4. Exit")

    
#     choice = int(input("Enter your choice: "))

#     if choice == 1:
#         amount = int(input("Enter deposit amount: "))
#         balance = balance + amount
#         print("Amount deposited successfully")
#         print("Available Balance:", balance)

#     elif choice == 2:
#         amount = int(input("Enter withdrawal amount: "))

#         if amount <= balance:
#             balance = balance - amount
#             print("Withdrawal successful")
#             print("Available Balance:", balance)
#         else:
#             print("Insufficient Balance")

#     elif choice == 3:
#         print("Your Balance is:", balance)

#     elif choice == 4:
#         print("Thank you for using our bank!")
#         break

#     else:
#         print("Invalid Choice")
#         except ValueError:
# print("Invalid input. Please enter a number.")
# try:
#  num = int (input ("Enter a number : "))
# result = 100/num 
# print("result = ",result )
# except ZeroDivisionError:
# print("dont enter 0 , it will give an error ")
# except ValueError:
# print("please enter numeric value ")


# try:
#     num = int(input("Enter a number: "))
#     result = 100 / num
#     print("Result =", result)

# except ZeroDivisionError:
#     print("Don't enter 0, it will give an error.")

# except ValueError:
#     print("Please enter a numeric value.")
# except NameError:
#     print("variable is not declared.")
# finally:
#     print("in finally block")


# for x in range(5):
    # print("hello world")
    # print(x) it will start from 0 10 4
    
#    sum=0
# for x in range (10,21,2):
      
#         print(x)


student_list = ["neha","amit","john","seema"]
# print(student_list)
# student_list[2] = "Janvi"
# print(student_list[2])

for student in student_list:
    print(student)


    # employee_list = ["sai","priya","gayatri","darshana"]
    # print(employee_list)

    student_list.append("Ram")
    student_list.remove("neha")
    del student_list[1]

    for student in student_list:
        print(student)
