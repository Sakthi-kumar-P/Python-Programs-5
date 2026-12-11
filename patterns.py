#square pattern
n = 4
for i in range(n):
   for j in range(n):
       print("*",end="")
   print()

#right angled triangle
n = 5
for i in range(1,n+1):
   for j in range(i):
       print("*",end="")
   print()

#iverted right angled triangle
n = 5
for i in range(n,0,-1):
   for j in range(i):
       print("*",end="")
   print()   

#pyramid
n = 5
for i in range(1,n+1):
    spaces=""*(n-i)
    stars= "*"*(2*i-1)
    print(spaces+stars)

#diamond
n=5
for i in range(1,n+1):
    print(" "*(n-i)+"*"*i)
for j in range(n-1,0,-1):
    print(" "*(n-i)+"*"*i) 
