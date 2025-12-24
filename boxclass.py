class Classbox:
    def __init__(self, heigth, width,deepth):
        self.heigth=heigth
        self.width=width
        self.deepth=deepth

    def __str__(self):
        return f"Classbox (h={self.heigth},w={self.width},d={self.deepth})"
    
    def __add__(self,other):
        return Classbox,(
            self.heigth+ other.heigth,
            self.width + other.width,
            self.deepth + other.deepth
        )

    def __sub__(self,other):
        return Classbox(
            max(0,self.heigth - other.heigth),
            max(0,self.width-other.width),
            max(0,self.deepth - other.deepth )
        )
    def __mul__(self,value):
        return Classbox(
            self.heigth *value,
            self.width * value,
            self.deepth * value
        )
    
b1 =Classbox(10,5,66)
b2 =Classbox(4,2,1)

print(b1)
print(b2)

print(b1+b2)
print(b1-b2)
print(b1*2)