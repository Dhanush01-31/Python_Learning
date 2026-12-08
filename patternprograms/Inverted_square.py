def Inverted_square():
    try:
        n = int(input('Enter the number : '))
    except ValueError:
        return False
    if n <= 0:
        return False
    for i in range(n,0,-1):
        for j in range(1,i+1):
            print('*',end=' ')
        print()

Square = Inverted_square()

if not Square:
    print('Please enter an integer in the field and give a number greater than 0')

print(Square)