class Person:
  def __init__(self, frame, lname):
    self.firstname = frame
    self.lastname = lname

  def printname(self):
    print(self.firstname, self.lastname)

class Student(Person):
  def __init__(self, frame, lname, year):
    super().__init__( frame, lname)
    self.graduationyear = year

x = Student("Jaggu", "Bandar", 2067)
x.printname()
print(x.graduationyear)


                     