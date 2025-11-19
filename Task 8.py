# write a program to remove consecutive duplicate characters from the string

s="aaabbbccc"
s1=""
for i in s:
    if i not in s1:
        s1=s1+i
print(s1)