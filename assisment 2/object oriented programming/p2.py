class student:
    total_std = 0
    def __init__(self,name,marks1,marks2,marks3):
        self.name = name
        self.marks1 = marks1
        self.marks2 = marks2
        self.marks3 = marks3
        student.total_std =+ 1
    def all(self):
        return f"{self.name}{self.marks1}-{self.marks2}-{self.marks3}"

    def get_Average(self):
        return (self.marks1+self.marks2+self.marks3)//3

s1=student("viraj ",35,45,55)
s2=student("ayush",86,58,96)

# print ("details:",s1.all())
print ("average:",s1.get_Average())
print(s2.get_Average())
