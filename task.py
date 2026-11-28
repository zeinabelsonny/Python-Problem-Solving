############ 111111111 ###############
user_string =input('please enter your word: ').strip()
my_nums=[]
for item in user_string:
    if item.isalpha()==True:
        print(item, end='')
    else:
        my_nums.append(item)

sum=0

for item in my_nums:
    sum+=int(item)
print(f', Sum: {sum}')       
############ 2222222222 ###############

password=(input('enter pass'))

while len(password)>= 8 and len(password)<=16:
   for pass_item in password:
       if pass_item.isupper()==True:
           print('\"Password is Secure\"')
else:
    print('Unvalid Password')
############# 33333333 ##############
price=int(input('enter price: ').strip())
isMember=str(input('enter Yes or No ')).strip().capitalize()
if price < 50:
    
    if isMember=='Yes':
       price-=0.05*price
       print(f'price= {price}')
    else:
        print(f'price= {price}')
    
elif price>=50 and price<=100:
        price-=0.1*price
        if isMember=='Yes':
                   price-=0.05*price
                   print(f'price= {price}')
        else:
            print(f'price= {price}')
        
        

elif price>100:
              
      price-=0.2*price
      if isMember=='Yes':
          price-=0.05*price
          print(f'price= {price}')
      else:
          print(f'price= {price}')
############# 44444444 ##############
print('enter 2 lists')
list1=input('your first list: ').split(',')
list2=input('your second list: ').split(',')
list3=list1+list2
list4=[]
for item in list3:
    if list3.count(item)>1 and item not in list4:
        list4.append(item)
print(list4)
############# 555555555 ##############

my_dict={
    'Sam':[95,90,92],
    'Ali':[80,90,85],
    'Sara':[75,80,82],
}

for names in my_dict:
    #    print(names)
    #    print(my_dict[names])
       total=0
       for i in my_dict[names]:
              total+=i
              average=total/3
       if average > 90:
            print(f'{names}: Average= {average:.1f} - Honor Roll')
       else:
            print(f'{names}: Average= {average:.1f}')
############# 6666666666 ##############
word1=input('enter word1:').strip()
word2=input('enter word2:').strip()
if len(word1)==len(word2):
    for item1 in word1 :
        for item2 in word2:
############# 7777777777 ##############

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
############# 888888888 ##############
my_list=input('enter a list with duplication:').split(',')
for i in my_list:
############# 999999999 ##############
n=int(input('enter a num: '))
fact=1
i=1
while i <= n:
 fact*=i
 i+=1
print(f'Factorial is: {fact},',end='')
total=0
while n >=1:
  total+=n
  n-=1

print(f' Sum is:{total}.',end='')

if fact % total==0:
   print(f' {fact} is divisable by {total}')
else:
   print(f" {fact} is not divisable by {total}")
############# 10 ##############
items = {'apple': 0.5, 'bread': 2.0, 'milk': 1.5}
option=str(input('wanna Add or Remove? ')).strip().capitalize()
item=tuple(input('choose one or more item: '.strip().lower().split(',')))
cart=[]

totalBill=0
if option == 'Add':
    cart.append(item)
    # print(cart)
    for i in cart:
       totalBill+=items[tuple(item)]
    print(f'Total Bill: {totalBill}$')

elif option == 'Remove' and option in items:
    totalBill-= items[item]
    print(f'Total Bill: {totalBill}$')
else:
    print("Item chosen not found!")
############# 11 ##############
palindrome =list(input('enter a word to check: ').strip().lower())

for i in palindrome:
    if i.isspace()==True:
       palindrome.remove(i) 
    #    print(palindrome) 

# print(palindrome) 
reversed_copy=palindrome.copy()
reversed_copy.reverse()  
# print(reversed_copy)
# print(palindrome==reversed_copy)

if palindrome==reversed_copy:
    print('True')
else:
    print('False')
############# 12 ##############
num=int(input('enter a num: ').strip())
for rows in range (1,num+1) :#1
    for cols in range (1,num+1) :#1 1 1 1
        print(rows,end='')
    print()
############# 13 ##############
myList=input('enter a list of items: ').strip().split(',')
peak=[]

for number in myList:
    # print(myList.index(number)+1)
     if myList.index(number,0,)==0 or myList.index(number,0,)==len(myList)-1:
         continue
     if number > myList[myList.index(number)+1] and number > myList[myList.index(number)-1]:
         peak.append(int(number))
print(f'Peaks: {peak}')
############# 14 ##############
my_dict= {'A': 1, 'B': 2, 'C': 1}
# print(my_dict.values())
v=[]
for key in my_dict:
    temp=my_dict.values()
    key, temp = temp, key
print(key)
print(temp)
############## 15 ##############
word=input('enter a word: ').strip()
my_dict={}
my_indecies=[]
for vowel in word:
    if vowel in ['a','e','i','o','u']:
        # print(word.index(vowel))
        my_indecies.append(word.index(vowel))
print(vowel)
print(my_indecies)




    
            

    
