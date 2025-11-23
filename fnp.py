def check(a):
    for i in range (2,a):
        if a%i==0:
            print(a,"not a prime")
            break
    else:
            print(a,"is prime")    
check(29)            