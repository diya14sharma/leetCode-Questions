# cook your dish here
t=int(input())
for i in range(1,t+1):
    n=int(input())
    fact=1
    for j in range(1,n+1):
        fact=fact*j
    print(fact)