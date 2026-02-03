hight= float(input("enter hight"))
weight=float(input('enter weight'))
bmi =weight/(hight/100)**2
print('your bmi is',bmi)
if bmi <= 18.4:
    print('you are under weight')
elif bmi <= 24.9:
    print('you are healthy')
elif bmi <=29.9:
    print('you are over weight')
elif bmi <=34.9:
    print('you are seriously over weight')
else :
    print('you are obese')