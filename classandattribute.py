# class Dog:
#     sepecies="canien"
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age

        
# dog1=Dog("jerman shapper",5)
# dog2=Dog("charlie", 5)

# print("before change")
# print(dog1.name,dog1.age, dog1.species)
# print(dog2.name,dog2.age,dog2.species)

# print("\ndog1 __dict__", dog1.__dict__)
# print("\ndog1 __dict__", dog2.__dict__)


# dog1.species="wolf"
# print(dog1.name,dog1.age, dog1.species)
# print(dog2.name,dog2.age,dog2.species)

# print("\ndog1 __dict__", dog1.__dict__)
# print("\ndog1 __dict__", dog2.__dict__)


#  2 Instance and class ,method  
# -> learn when to use @ class method and @ stattic method vs regular instance methods.
# class Student:
#     school_name=("nams international schoool !")

#     def __init__(self,name,grade):
#         self.name=name
#         self.grade=grade
    
#     def show_info(self):
#         print(f"Name:{self.name},Grade{self.grade}")

#     @ classmethod
#     def change_school(cls, new_School_name):
#         cls.school_name=new_School_name

#     @ staticmethod
#     def is_passed(marks):
#         return marks >=40

# s1=Student("Hari","A")
# s1.show_info

# print(Student.school_name)
# Student.change_school
# print(Student.school_name)

# print(Student.is_passed(50))
# print(Student.is_passed(20))


# publiv and private +@property and setter 

class BankAccount:
    def __init__(self,owner):
        self.owner=owner
        self.__balance=0
    @property
    def balance(self):
        return self.__balance
    
    @balance.setter
    def balance(self,value):
        if value >=0:
            print("Balance cannot be negative !")
        else:
            self.__balance = value

    def deposit(self,amount):
        self.balance +=amount
        print(f"deposite {amount}.New Baalnce:{self.__balance}")

    def withdraw(self,amount):
        if amount < self.__balance:
            print("INSUFFICIENT funds !")
        else:
            self.__balance -= amount
            print(f"withdraw{amount}.Remaning balance{self.balance}")
class StudentAccount(BankAccount):
        bank_name="student Saving bank"
        def __init__(self, owner,student_id,balance):
            super().__init__( owner,balance)
            self.student_id=student_id

        def show_details(self):
            print("Bank name",self.bank_name)
            print("owner name",self.owner)
            print("Student id",self.student_id)
            print("Current balance",self.balance)


name1=StudentAccount("prakash","sts101",500)
name1.show_details()
name1.deposit(5000)
name1.withdraw(3200)
name1.show_details()
name1.balance=-100