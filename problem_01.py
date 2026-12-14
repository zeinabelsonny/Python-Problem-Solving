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