def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    if b!= 0:
       return a/b
    else: 
       return "Error: Division by zero!"

if __name__ == "__main__":
    print("Simple Calculator")
    print("5 + 3 =", add(5, 3))
    print("10 - 4 =", sub(10, 4))
    print("6 * 7 =", mul(6, 7))
    print("15 / 3 =", div(15, 3))