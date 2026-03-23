import array as arr
array1=arr.array('i',[1,3,5,3,7,9,3])
m=0
for i in array1:
    if i==3:
        m+=1

print("No. of occurences of 3 in the array =", m)
array1.reverse()
print("Reversed array =", array1)