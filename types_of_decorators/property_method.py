class student:
    def __init__(self,physics,chemistry,maths):
        self.physics = physics
        self.chemistry = chemistry
        self.maths = maths
    @property    
    def percentage(self):
        return str((self.physics+self.chemistry+self.maths)/3)+"%"
        
student1 = student(99,95,94)
print(student1.percentage)
student1.physics = 89
print(student1.percentage)        