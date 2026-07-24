num_1=input('enter a number: ')
num_2=input('enter a number: ')
choice=input('enter your choice (1-4): ')
#Addition
if choice ==1:
    sum=num_1 + num_2
    print('addition of ',num_1, num_2, 'is : ',sum)
#subtraction
if choice ==2:
    difference = num_1 - num_2
    print('Difference of ',num_1, num_2, 'is : ',difference)
#multiplication
if choice ==3:
    mul=num_1*num_2
    print('multiplication of ',num_1, num_2, 'is : ',mul)
#division
if choice ==4:
    div=num_1/num_2
    print('division of ',num_1, 'by', num_2, 'is : ',div)
if choice not in [1, 2, 3, 4]:
    print("Invalid choice. Please enter a number between 1 and 4.")
