menu={
    'coffee':50,
    'pasta':90,
    'noddles':25,
    'friderise':90,
    'tea':20,
    'americano':100
}

print("Welcome to the menu")
print('coffee:50','\npasta:90','\nnoddles:25','\nfriderise:90','\ntea:20','\namericano:100')

items=input('please enter your order:')
total_price=0
if items in menu:
    total_price+=menu[items]
    print(f'your items is {items}')
else:
    print('Sorry we do not have that item on our menu.')    

items_2=input('you want to add another items?(y/n)')
if items_2=='y':
    items_2=input('please enter your order again:')
    if items_2 in menu:
        total_price+=menu[items_2]
        print(f'your items_2 is {items_2}')  
    else:
        print('Sorry we do not have that item on our menu.')      
print(f'your total bill is {total_price}')        
print("Thank you for visiting with us.")