# file= open("note.txt","w")
# file.write("\n my name is santosh sunar")
# file.close()

# file= open("note.txt","a")
# file.write("\n I am as a poor beginner of python")
# file.close()

# file =open("note.txt","r")
# conntent=file.read()
# print(conntent)
# file.close()


# file= open("note.txt","w")
# for i in range(1,6):
#     name=input(f"enter the name for times{i} ",)
#     file.write(name +"\n")

# file.close()

# file= open("note.txt","w")
# for number, line in enumerate (file, start=1):
#     print(f"the number {number}.{line.strip}")

# file.close()
# csv file which helps to record write read , store read and display, count total number
import csv
# with open ("student.csv","w",newline="") as file:
#     writer=csv.writer(file)
#     writer.writerow(["id","name","age"])
#     writer.writerow([1, "ram", 18])

# with open ("student.csv""a",newline="") as file:
#     writer=csv.writer(file)
#     writer.writerow([2,"sita", 19])


#---- read and display all students recods

# with open ("student.csv","r",newline="") as file:
#     reader=csv.reader(file)
#     for row in reader:
#         print(row)


#---- store 3 product details into products 

# with open("student.csv","w",newline="") as file :
#     writer=csv.writer(file)
#     writer.writerow(["id","name","pricee"])

#     product=[

#         [12,"computer",25600],
#         [13,"laptop",65000],
#         [16,"phone",58000]
#     ]
#     writer.writerow(product)

# Count total number of records in students.csv

# with open("student.csv","r",newline="")as file:
#     reader=csv.reader(file)
#     for _ in reader:
#         count +=1
#     print("total rows",count)
 
# ask uder input and save as new row in student.csv

sid=input("enter student id:")
name=input("enter studnet name :")
age=input("enter student age:")

with open("student.csv","a",newline="") as file:
    writer=csv.writer(file)
    writer.writerow([sid,name, age,])

    print("records added successfully!") \
    