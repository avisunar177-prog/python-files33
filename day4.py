# age= 16
# Gender="female"


# if Gender=="male" and age>=18:
#     print("you are eligible for citizenship")
#     print("please visit office")
# elif Gender == "feamle" and age>=16:
#     print("you are eligiblr for citizenship")
#     print("please visit office")
# else:
#     print("you  are too young to get citizesnhip")
#     print("please try again after few year")

# age=13
# passed_12=True

# if passed_12:
#     if age >=15:
#         print("yes collect the citizenship")
#     else:
#         print("Not eligible")
# else:
#     if age>=18:
#         print("you are eligible")
#     else:
#         print("you are not eligble")

# if passed_12 and age>=15:
#     print("yes collect the citizenship")
# elif not passed_12 and age>=18:
#     print("yes collect the citizenship")
# else:
#     print("you are not eligible")

# percentage=12

# if percentage >=90 and percentage <=100:
#     print("A+")
# elif percentage >=80 and percentage < 90:
#     print("A")
# elif percentage >=70 and percentage <80:
#     print("A")
# elif percentage >=60 and percentage <70:
#     print("B+")
# elif percentage >=50 and percentage <60:
#     print("B")
# elif percentage >=40 and percentage <50:
#     print("C+")
# elif percentage >=30 and percentage <40:
#     print("D+")
# elif percentage >=20 and percentage<30:
#     print("E")
# elif percentage >=10 and percentage<20:
#     print("NG")
# else:
#     print("invalid")
# user_name =input("enter your name")
# user_age= int(input("enter your age")) # explict conversion 

# print("your name is :", user_name)
# print("your age is",user_age)
# print("aafter 5 year you will be",user_age+20)
# # print("aafter 5 year you will be",int(user_age)+20)


name=input("enter the name ")
age=int(input("enter your age",))
passed_12=input("Are you SEE Graduate (y/n):")

if passed_12=="y":
    if age >=15:
        print("yes collect the citizenship")
    else:
        print("Not eligible")
elif passed_12=="n":
    if age>=18:
        print("you are the citizeship")
    else:
        print("you are not eligble")
else:
    print("invalif answer for the second question, it should be either 'y' ot 'n'")