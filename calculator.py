n1 = int(input("enter a n1: "))
op = (input("enter a op (+,-,*,/): "))
n2 = int(input("enter a n2: "))

operations = {
    "+": n1 + n2,
    "-": n1 - n2,
    "*": n1 * n2,
    "/": n1 / n2
}
print("result = ", operations[op])





