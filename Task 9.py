
# Given a number
# create a dictionary where keys are each digit,values are text version of each digit

n=int(input("Enter the number"))
s=str(n)
l=['zero','one','two','three','four','five','six','seven','eight','nine']
d={}
for i in s:
       d[i]=l[int(i)]
print(d)