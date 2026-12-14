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