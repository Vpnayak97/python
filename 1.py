<<<<<<< HEAD

m1 = int(input("Enter marks for test1 : "))
m2 = int(input("Enter marks for test2 : "))
m3 = int(input("Enter marks for test3 : "))

best_of_two = sorted([m1, m2, m3], reverse=True)[:2]
average_best_of_two = sum(best_of_two)/2

print("Average of best two test marks out of three test’s marks is", average_best_of_two)

# Program 2: Palindrome & Digit Occurrence
num = input("Enter a value : ")
if num == num[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")

for i in range(10):
    if num.count(str(i)) > 0:
=======

m1 = int(input("Enter marks for test1 : "))
m2 = int(input("Enter marks for test2 : "))
m3 = int(input("Enter marks for test3 : "))

best_of_two = sorted([m1, m2, m3], reverse=True)[:2]
average_best_of_two = sum(best_of_two)/2

print("Average of best two test marks out of three test’s marks is", average_best_of_two)

# Program 2: Palindrome & Digit Occurrence
num = input("Enter a value : ")
if num == num[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")

for i in range(10):
    if num.count(str(i)) > 0:
>>>>>>> d1f03595d9ef259d5fa5c201d76a15df9068a701
        print(f'{str(i)} appears {num.count(str(i))} times')