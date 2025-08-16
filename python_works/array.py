"""list = [1, 2, 3, "GFG", 2.3]
print (list)
print (list[2])
print (len(list))
print (list)

capital_city = {"Nigeria": "Abuja", "Zambia": "Lusaka", "Rwanda": "Kigali"}
for country, capital in capital_city.items():
    print(f"{capital} is the capital of {country}")"""
"""
name = input("Enter your name: ")
greeting = 'Hello ' + name 
print(greeting)"""

authors = ['Harsh Bhasin', 'Mark Lutz', 'Shiv']
print(authors)
combined =[1, 'Harsh', 23.4, 'a']
print(combined)
list3= []
print(list3)
listoflist = [1, [1,2], 3]
print(listoflist)
tup1= (2, 3)
print(tup1)
(a, b) = tup1
print('The first element is ',a)
print('The second element is ',b)
tup2=(101, 'Hari')
tup3=(102,'Shiv')
(code1, name1)=tup1
(code2, name2)=tup2
print('The code of ', name1,' is ',code1,'\nThe code of',name2, ' is ',code2)

print('Enter the first number\t:')
num1= int(input())
print('Enter the second number\t:')
num2= int(input())
print('\nThe numbers entered are ',num1,' & ', num2)
(num1, num2) = (num2, num1)
print('\nThe numbers now are ',num1,' & ', num2)