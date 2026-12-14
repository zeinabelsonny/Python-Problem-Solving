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