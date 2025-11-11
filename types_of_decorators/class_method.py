class person:
    name = "naveen"
    @classmethod    
    def changename(cls, name):
        cls.name = name
p1 = person()
p1.changename("jagan")
print(person.name) 
print(p1.name)
#print(p1.changename)          