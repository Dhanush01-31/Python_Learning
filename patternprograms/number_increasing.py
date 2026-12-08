def number_increasing():
    try:
        n = int(input('Enter no of rows : '))
    except ValueError:
        return False
    if n <= 0:
        return False

    for i in range(1,n+1):
        for j in range(1,i+1):
            print(j,end=' ')
        print()

number_pattern = number_increasing()

if number_pattern:
    print(number_pattern)
else:
    print('Please give a number greater than 0 and only enter an integer in the field ')



