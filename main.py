amt=int(input("Enter amt. for withdraw :"))

n1= amt//100
n2= (amt%100)//50
n3= ((amt%100)%50)//10

print("100 rupee notes:", n1)
print( "50 rupee notes:", n2)
print("10 rupee notes:", n3)