num_start = int(input("Enter the start number/larger number: ")) 
num_end = int(input("Enter the end number/smaller number: ")) 
for number in range(num_start, num_end + 1): 
    square = number * number 
if square % 2 == 0: 
     print(square, "is even")
     
for number in range(num_start, num_end + 1): 
    square = number * number 
    if square % 2 != 0: 
        print(square, "is odd")


