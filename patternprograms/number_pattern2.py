'''

1
22
333
4444
55555

'''

n = input('Enter the number : ')

value_error = False

try:
    n = int(n)
except ValueError:
    value_error = True

if value_error:
    print('Please Enter an integer in the input field')
else:
    if n <= 0:
        print('Please enter a number greater than 0')
    else:
        for i in  range(1,n+1):
            for j in range(1,i+1):
                print(i,end='')
            print()

