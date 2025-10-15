from unicodedata import digit




num=153
digit=len(str(num))
original=num
s=0
while num>0:
    rem=num%10
    s=s+rem**digit
    num=num//10
if original==s:
    print("Armstrong")
else:
    print("Not Armstrong")