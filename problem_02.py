password=(input('enter pass:'))

while len(password)>= 8 and len(password)<=16:
    for pass_item in password:
        if pass_item.isupper()==True:
            print('\"Password is Secure\"')
    break
else:
    print('Unvalid Password')