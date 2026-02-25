class Calc:
    def add(self,x,y):
        return x+y
    def sub(self,x,y):
        return x-y
    def multiplication(self,x,y):
        return x*y
    def div(self,x,y):
        return x/y
calc=Calc()
print("Addition of Numbers:",calc.add(10,5))
print("Subtraction of Numbers:",calc.sub(24,6))
print("Multiplication of Numbers:",calc.multiplication(2,6))
print("Division of Numbers:",calc.div(2,9))