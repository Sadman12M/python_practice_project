day_of_week=input("Enter the day of week ").lower()

print(day_of_week)

if day_of_week=="Saturday " or day_of_week=="Sunday":
    print("I will Learn LIVE DevOps")
else:
    print("I will practice DevOps")
 

user_input=int(input("Enter number "))#Type casting 

user_input2=int(input("Enter number "))



choice= input("Enter the operations +,-,*,/")
if choice=="+":
    sum_of_num=user_input2+user_input
    print("Addition",sum_of_num)
elif choice=="-":
    diff_of_num=user_input-user_input2
    print("Subtraction is ",diff_of_num)
elif choice =="*":
    multiplication_of_two_num=user_input*user_input2
    print("Multiplication ",multiplication_of_two_num)
elif choice =="/":
    division_of_two_num=user_input/user_input2
    print("Division",division_of_two_num)
else:
    print("Invalid choice ")
