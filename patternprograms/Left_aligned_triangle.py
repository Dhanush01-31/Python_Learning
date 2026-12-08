# n = int(input('Enter number : '))
# i = n
# for row in range(1,n+1):
#     for col in range(1,n-row+1):
#         print(' ',end=' ')
#     for k in range(1,n+1):
#         if k >= i:
#             print('*',end=' ')
#     i-=1
#     print()


# solved only using i and j 

n = int(input('Enter the number : '))

for i in range(1,n+1):
    for j in range(1,n-i+1):
        print(' ',end=' ')
    for k in range(1,i+1):
        print('*',end=' ')
    print()

