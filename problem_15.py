word=input('enter a word: ').strip()
my_indecies=[]
for vowel in word:
    if vowel in ['a','e','i','o','u']:
        # print(word.index(vowel))
        # my_indecies.append(word.index(vowel))
        # print(vowel,end=' ')
        # print(word.index(vowel))
        my_indecies.append(word.index(vowel))
        print(dict.fromkeys(vowel, my_indecies))
        #معرفتش اهندلها بصلحها من مكان تبوظ من مكان تاني🫠