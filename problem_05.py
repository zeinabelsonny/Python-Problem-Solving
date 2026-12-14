my_dict={
'Sam':[95,90,92],
'Ali':[80,90,85],
'Sara':[75,80,82],
}

for names in my_dict:
#    print(names)
#    print(my_dict[names])
    total=0
    for score in my_dict[names]:
            total+=score
            average=total/3
    if average > 90:
        print(f'{names}: Average= {average:.1f} - Honor Roll')
    else:
        print(f'{names}: Average= {average:.1f}')