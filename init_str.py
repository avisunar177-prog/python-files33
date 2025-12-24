class Recatange:
    def __init__(self,length, width):
            self.length=length
            self.width=width
    
    def __add__(self,other):
         return Recatange(
              self.length+other.length,
              self.width+other.width)
    
    def __str__(self):
          return f"Rectangle leng={self.length}, width={self.width}"
          

r1=Recatange(5,6)  
r2=Recatange(223,55)
r3=r1+r2
print(r3)
# print(f"the sum {sum}")

# print(f"Area:{r1.length*r1.width}")