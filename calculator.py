class Calculator:
    def add(self,a,b):
        return a + b
    def subtract(self,a,b):
        return a - b
    def multiply(self,a,b):
        return a * b
    def divide(self,a,b):
        if b == 0:
            return "cannot devide by zero"
        return a / b
    def save_history(self,expression,result):
        with open("history.txt","a") as file:
            file.write(f"{expression}={result}\n")
    