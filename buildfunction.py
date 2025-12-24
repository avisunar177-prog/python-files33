# 1.use  map to get the sqaures of numbers

# numbers= [1,2,3,4,5]

# squares=list(map(lambda x:x*x,numbers))
# print(squares)
# 2. use map to convert strings into upper case
# words=["apple","bananna","cat"]
# upper_words=list(map(lambda w: w.upper(),words))

# print(upper_words)

# 3. use filter to get even number

# lists=[2,3,4,5,6,7,8,9,10]

# even_number=list(filter(lambda n:n%2==0,lists))
# print(lists)

# 4. Combine map and filter filter even numbers then sqaures numbers

# numbers=[1,5,6,7,9,10]

# even_number=(list(map(lambda x: x*x, filter(lambda n:n%2==0, numbers))))
# print(even_number)

# 5. Filter the name "a " from list

# names=["hari","gita","sita","shyam"]

# a_names=list(filter(lambda name:name.startswith("a"),names))
# print(a_names)

# Decorator 
# 1 Decorator to print start and end message steps:

# def decorator_function(func):
#     def function_is ():
#         print("Function is starting")
#         func()
#         print("function is ended ")
# @decorator_function
# def greet():    
#     print("hello, Welcome ! ")

# greet()

# Decoarator to calculate Execution time

#     def wrapper ():
#         start = time.time()
#         func()
#         end=time.time()
#         print(f"Execution time:{end-start}second")
#         return wrapper

# @time_calculator
# def process():
#     for i in range(100000000000):
#         pass    
# process

# 3  decorater to convert output to UPPERCASE

# def to_uppercase(func):
#     def wraapper(*args,**kwargs):
#         result= func(*args,**kwargs)

#         return result.upper()
#     return wraapper
# @ to_uppercase
# def leeter():
#     return "namasker hari"
# print(leeter())

# decorater to  print the function arguments

# def function_arguments(func):
#     def wrapper(*args,**kwargs):
#         print("Arguments:", args, kwargs)
#         result= func(*args,**kwargs)

#     return wrapper
# @ function_arguments
# def add(a,b):
#     return a+b
# print(add(5,6))

# 4 Generators ( basic level)

# 1. Generator for number 1 to 5
# def gen_number():
#     for number in range(1,10):
#         yield number
# for num in gen_number():
#     print (num)

# # 2. sqaure number
# def gen_number():
#     for number in range(1,10):
#         yield number*number
# for num in gen_number():
#     print (num)

# 2. Even  number
# def even_number(n):
#     for number in range(1, n+1):
#         if number % 2==0:
#             yield number
# for num in even_number(10):
#     print (num)

# 4 generate for character of a string

# def cha_generator(text):
#     for ch in text:
#         yield ch
# gen= cha_generator("hello")
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))