numbers=[]
while True:
    input_from_user=input("Typing number - Press Enter to quit: ")
    if input_from_user=="":
        break
    try:
        num=float(input_from_user)
        numbers.append(num)
    except ValueError:
        print("Need to type a valid number: ")
numbers.sort(reverse=True) 
print("These are 5 greatest numbers from your list: ")
for i in numbers[:5]:  
    print(i)