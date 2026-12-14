num=str(input('enter multi digit num: ')).strip()

if len(num)>1:
    total=0
    for i in num:
            total+=int(i)
    while len(str(total))>1:
        new_total=total
        total=0
        for j in str(new_total):

            total+=int(j)
    print(total)    
else:
    print('enter a valid num please!')