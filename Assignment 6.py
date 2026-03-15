#E1:
numbers=[]
while True:
    input_from_user = input("Typing number - Press Enter to quit: ")
    if input_from_user == "":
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

print("----------------------------------")

#E2:
def guess_season(month):
    seasons = ("Winter","Spring","Summer","Autumn")
    if month in [12, 1, 2]:
        return seasons[0]
    elif 3<=month<=5:
        return seasons[1]
    elif 6<=month<=8:
        return seasons[2]
    elif 9<=month<=11:
        return seasons[3]
    else:
        return "This is not a month number, type again."
month = int(input("Type the number of a month: "))
season = guess_season(month)
if "This is not a month number, type again." not in season:
    print("The season in month " + str(month) + " is " + season)
else:
    print(season)

print("----------------------------------")

#E3:
def track_name():
    names=set()
    while True:
        name = input("Type a name here: ")
        if name == "":
            break  
        if name in names:
            print("This name is exists already, type new name.")
        else:
            print("This name has been saved.")
            names.add(name)
    print("This is the list of names that you have entered: ")
    for n in names:
        print(n)
track_name()

print("----------------------------------")

#E4:
def word_frequency(text): 
    words=text.lower().split()  
    total_words=len(words)  
    counts = {} 
    for w in words:
        counts[w]=counts.get(w, 0) + 1
    sorted_words=sorted(counts.items(), key=lambda x: x[1], reverse=True)[:5]
    top_5=dict(sorted_words)
    sum_top_5=sum(top_5.values())
    proportion=(sum_top_5 / total_words)*100
    print("Top 5:", top_5)
    print("Total words:", total_words)
    print("Proportion of 5 most common words:", sum_top_5, "/", total_words, "=", round(proportion, 2), "%")
text_input=input("Type your text you want here to count and analyze: ")
word_frequency(text_input)

print("----------------------------------")

#E5:
def remove_odd_numbers(numbers):
    return [n for n in numbers if n % 2 == 0]
input_string=input("Type a list of numbers here, remember to separate them by press Space: ")
original_list=list(map(int, input_string.split()))
remove_odd_numbers_list=remove_odd_numbers(original_list)
print("This is your original list: ", original_list)
print("This is your original list, but removed odd numbers: ", remove_odd_numbers_list) 