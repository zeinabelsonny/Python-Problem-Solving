print('enter 2 lists')
list1=input('your first list: ').split(',')
list2=input('your second list: ').split(',')
list3=list1+list2
list4=[]
for item in list3:
    if list3.count(item)>1 and item not in list4:
        list4.append(item)
print(list4)