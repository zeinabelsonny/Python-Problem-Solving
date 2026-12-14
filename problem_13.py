myList=input('enter a list of items: ').strip().split(',')
peak=[]

for number in myList:
    # print(myList.index(number)+1)
     if myList.index(number,0,)==0 or myList.index(number,0,)==len(myList)-1:
         continue
     if number > myList[myList.index(number)+1] and number > myList[myList.index(number)-1]:
         peak.append(int(number))
print(f'Peaks: {peak}')