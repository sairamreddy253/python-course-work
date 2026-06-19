'''n =int(input("enter the size: "))
for i in range(1, n+1):
    print('x' * i)'''
'''output:-
x
xx
xxx
xxxx'''

'''     ----for A program-----
n =int(input("enter the size: "))
m = n//2
for i in range(n):
    for j in range(n):
        if j == 0 or j==n-1 or i==0 or i==m:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()
* * * * * * * 
*           * 
*           * 
* * * * * * * 
*           * 
*           * 
*           *'''


'''     -----for B program----
n =int(input("enter the size: "))
m = n//2
for i in range(n):
    for j in range(n):
        if j == 0 or j==n-1 or i==0 or i==n-1 or i==m:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()

* * * * * * * 
*           * 
*           * 
* * * * * * * 
*           * 
*           * 
* * * * * * * '''

'''     -----for G program------
n =int(input("enter the size: "))
m = n//2
for i in range(n):
    for j in range(n):
        if j == 0 or i==0 or (i==n-1  and j<=m) or (j==m and i>=m) or (i == m and j>=m)or (j==n-1 and i>=m):
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()
* * * * * * * * 
*               
*               
*               
*       * * * * 
*       *     * 
*       *     * 
* * * * *     * '''


'''      ----- for H program -----
n =int(input("enter the size: "))
m = n//2
for i in range(n):5
    for j in range(n):
        if j == 0 or j==n-1 or i==m:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()

*         * 
*         * 
*         * 
* * * * * * 
*         * 
*         * '''



'''                ---for J program---
n =int(input("enter the size: "))
m = n//2
for i in range(n):
    for j in range(n):
        if  i == 0 or j == m or (i==n-1 and j<=m) or (j==0 and i>=m):
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()

* * * * * * * * * 
        *         
        *         
        *         
*       *         
*       *         
*       *         
*       *         
* * * * * '''


''' --- for I program---

n =int(input("enter the size: "))
m = n//2
for i in range(n):
    for j in range(n):
       if i == 0 or i ==4 or j ==m:
          print('*',end=' ')
       else:
            print(' ',end=' ')
    print()

* * * * * 
    *     
    *     
    *     
* * * * * '''

n =int(input("enter the size: "))
m = n//2
for i in range(n):
    for j in range(n):
        if j == 0 or j == n-1 or i == j:
           print('*',end=' ')
        else:
            print(' ',end=' ')
    print()


