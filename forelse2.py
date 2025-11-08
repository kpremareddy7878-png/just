tuple1=(2,56,3,5,-1)
for i in tuple1:
    if i%6==0:
        print(i)
        break
    else:
        print("there is no number divisible by 6 in this sequence")
else:
    print("this is no number divisible by 6 in this sequence")