my_items = {'apple': 0.5, 'bread': 2.0, 'milk': 1.5}
option=str(input('wanna Add or Remove? ')).strip().capitalize()
item=str(input('choose one or more item: '.strip().lower().split(',')))
cart=[]

totalBill=0
if option == 'Add':
    cart.append(item)
    print(cart) 
    for i in cart:
       for element,price in my_items.items():
         if element in i:
           totalBill+=price
       print(f'Total Bill: {totalBill}$')

elif option == 'Remove' and item in cart:
    cart.remove(item)
    totalBill-=my_items[item]
    print(f'Total Bill: {totalBill}$')
else:
    print("Item chosen not found!") 