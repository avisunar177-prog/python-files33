# Number guessing gamne (using random)

# import random
# secret_number=random.randint(1,10)
# max_tries=5
# attempt=0

# print("Im thinkin of a number 1between 10")
# print(f"you have {max_tries} lives.")
# while attempt<max_tries:
#     guess=int(input("guess correct choice :"))
#     attempt +=1
#     if guess==secret_number:
#         print("current guess")
#         break
#     else:
#         print("x,Wrong guess !")
#         print(f"lives left:{max_tries-attempt}")
#     if attempt==max_tries:
#         print("game over ! you can't live any more")
#         print(f"the correct number was {secret_number}")

 # 2===. Age calculator using date time

# import datetime
# birth_year=int(input("enter your correct birthyear"))
# birth_month=int(input("enter the correct  birth month(1-12:"))
# birth_day=int(input("enter your birth day(1-31):"))

# today=datetime.now()
# birth_date=datetime(birth_year,birth_month,birth_day)

# age_year=today.year - birth_date.year
# age_months=today.month-birth_month.month
# age_day=today.day-birth_day.day


# if age_day <0:
#     age_months-=1
#     last_month=(today.month-1) if today.month > 1 else 12
#     last_month_year=today.year if today.month > 1 else today.year-1
#     days_in_last_month=(datetime(last_month_year, last_month % 12+1, 1)-datetime(last_month_year, last_month_year, 1)).days
#     age_day +=days_in_last_month

# if age_months<0:
#     age_year -=1
#     age_months+=12

# print(f"you are {age_year} years, {age_months} months, and {age_day} days old.")


# 3. Rock_paper_scissors game  in advance version 

import random 

option =["Rock","Paper", "scissors"]
user_score=0
computer_score=0

print("best of 3 _ let's paly ! ")

while user_score<2 and computer_score<2:
    user_choice=input("enter rock, paper, Scissors:").lower()
    if user_choice not in option:
        print("Incalid Choice")
        continue
    computer_choice=random.choice(option)
    print ("computer choice", computer_choice)

    if user_choice==computer_choice:
        print("It's  a tie")
    elif(
        (user_choice =="rock"and computer_choice=="scissors") or (user_choice=="paper" and computer_choice=="rock") or
        (user_choice=="scissors" and computer_choice=="paper")
        ): 
        print("you win this round!")
        user_score +=1
    else:
        print("computer wins this round")
        computer_score +=1
        print(f"score -> you :{user_score}| Computer:{computer_score}")
        print("-"*30)

if user_score >computer_choice:
    print("wow you win this game !")
else:
    print("computer win this game! ")