# import array as arr
from array import *
#val = array('i',[1,2,3,4,5,6,7,8,9]) #   --> i integer value store karne ke lie. 
# val = array('d',[1,2,3,4,5,6,7,8,9.2]) --> d float value store karne ke lie.
# val = array('u',['a','b','c'])         --> u character store karne ke lie hota.
# for i in range(0,len(val)):
#     print(val[i], end = " ")

# print('\n')
# for x in val:
#     print(x, end=",") # --> end ka kam hai data horizontal me krna or sab ke bich me value dena user ke hisab se.


# print("\n",val.typecode)  # --> ye typecode batata data integer h ya character hai ya float ya jo bhi ho.

# val.reverse()             # --> this is used for reverse the array in python easily.
# for i in range(0,len(val)):
#     print(val[i], end = " ")

# print("\n")
# val.insert(1,10)            # --> insert function se koi specific index pe value ko dal sakte hai and baki sab ek right me shift hojyega.
# val.append(99)              # --> append function se value last me add hojati hai.
# val[3] = 500                # --> or is se bas normally index 3 ka value replace hojyega.


# copyarray = array(val.typecode , (x*1 for x in val))  # --> ye pahle wala value ko copy karta hai.

 # copyarray.pop(4)      # --> ye index 4 se element koo hata deta hai
# copyarray.remove(2)     # --> ye specific element ko remove karta hai jaise ki isme 2 ho rha hai.

# val = array('i',[1,2,3,4,5,6,7,8,9])
# # a = val[3:6] 
# a = val[::-1]
# for i in range(0,len(a)):
#     print(a[i], end = " ")




# arr = array('i', [])
# n = int(input('Enter a number'))

# for i in range(0,n):
#     arr.append(int(input('enter next input')))

# for x in arr:
#     print(x,end=" ")



arr = array('i', [11,12,13,14,15,16,17,18])
i = arr.index(15)
print(i) 
