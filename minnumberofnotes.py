n=int(input("enter integer"))

c100=n//100
n=n%100

c20=n//20
n=n%5

c5=n//5
n=n%5

c2=n//2
n=n%2

c1=n//1
n=n%1

total_notes=c100+c20+c5+c2+c1
print(total_notes)