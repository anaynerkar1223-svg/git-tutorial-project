def is_prime(n):
    k=0
    for i in range (2,n):
        if n%i==0:
            break
        k=k+1
    if k==n-2:
        print("Is prime")
    else:
        print("Is not prime")
def main():
    a=int(input("Enter a number:"))
    is_prime(a)
main()