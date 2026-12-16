class Calculator:
    def addition(x,y):
        return x+y

    def substraction(x,y):
        return x-y

    def multiplication(x,y):
        return x*y

    def division(x,y):
        if y == 0:
            return Exception
        return x/y

    def exponential(x,y):
        return x ** y

    def module(x,y):
        return x%y
