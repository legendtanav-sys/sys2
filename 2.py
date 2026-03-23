# take input from user
rows = int(input("enter the amount of rows: "))
number = 1 #initializes with 1

print("Floyd's triangle")
# outer loop for number of rows
for i  in range(1, rows + 1):
    # inner loop for the number of columns
    for j  in range(1, i + 1):
        # display results
        print(number, end=' ')
        number = number + 1
    print()