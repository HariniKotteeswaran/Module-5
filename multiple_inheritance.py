class Calculation1:
    def Summation(self, a, b):
        return a + b

class Calculation2:
    def Subtraction(self, a, b):
        return a - b

class Derived(Calculation1, Calculation2):
    def Division(self, a, b):
        return a / b

x = float(input("Enter first number: "))
y = float(input("Enter second number: "))

calc = Derived()
print("Addition:", calc.Summation(x, y))
print("Subtraction:", calc.Subtraction(x, y))
print("Division:", calc.Division(x, y))
