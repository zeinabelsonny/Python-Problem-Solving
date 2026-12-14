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