entries = int(input("Enter number of entries:"))
dct={input('Enter key:'):input('Enter value:') for i in range(entries)}
search_value=input("Enter a value to search:")
for key, value in dct.items():
    if value == search_value:
        print("Key found:", key)
        break
    else:
        print("Value not found in dictionary")