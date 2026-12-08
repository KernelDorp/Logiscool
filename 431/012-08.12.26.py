#Practice lists
#Task 1

lenght_of_list = 10
numbers = []

while lenght_of_list > 0:
    new_number = int(input("Enter a number"))
    numbers.append(new_number)
    lenght_of_list -=1
odd = 0
even = 0
positive = 0
negative = 0
zero = 0
for i in numbers:
    if i > 0:
        positive +=1
    elif i <0:
        negative +=1
    else:
        zero +=1
    if  i % 2 == 0:
        even +=1
    else:
        odd +=1
print("Evens: %s\nOdds: %s\nPositives: %s\nNegatives: %s\nZeros: %s\n" %(str(odd), str(even), str(positive), str(negative), str(zero) ))
#Task 2
nums = [ 1, 2, 3, 4, 5, 4, 3, 6, 1, 0, 1, 3 ]
print(str(nums))
new_nums = []
skipped_nums = 0
for i in nums:
    if i not in new_nums:
        new_nums.append(i)
    else:
        skipped_nums += 1
    print(str(new_nums))
    print("Skipped nums: %s" %str(skipped_nums))
    new_nums.pop()
    print(new_nums)
    new_nums.pop(3)


list = [ 1, 2, 3, 4 ]
print(list)
list.extend("hElLo tHeRe")



















