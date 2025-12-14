#method 1
s=input("Enter a string:")
ls=list(s)
p=0
for i in range (int((len(ls))/2)):
    if ls[i]==ls[(len(ls))-1-i]:
        p=p+1
if p==int((len(ls))/2):
    print("Is Palindrome")
else:
    print("Is not palindrome")
#method 2
s=input("Enter a string:")
ls=list(s)
lp=ls[::-1]
if lp==ls:
    print("Is palindrome")
else:
    print("Is not a palindrome")
#method 3 by recursion
def is_palindrome(p):
   if len(p)==0 or len(p)==1:
      return True
   if p[0]==p[-1]:
      p.pop(0)
      p.pop()
      return is_palindrome(p)
   else:
      return False

def main():
   s=input("Enter a word:")
   ls=list(s) 
   p=ls
   d=is_palindrome(p)
   print(d)
main()
