#Task 1 - largest gap in a list
ranum = [12,33,39,67,85,40,15,99,86,34,4,78,10]
smallest = min(ranum)
greatest = max(ranum)
biggest_gap = greatest - smallest
print("The Smallest number is %s.\nThe Greatest Number is %s.\nThe Smallest number is at index %s.\nThe Greatest number is %s.\nThe gap between the smallest and the greatest number is of %s numbers.\n" %(str(smallest), str(greatest), str(ranum.index(smallest)), str(ranum.index(greatest)), str(biggest_gap)))

#Task2
nums = [ 12, 54,812]
wholenum = ""
for i in nums:
    wholenum += str(i)
wholenum = int(wholenum)
#Task 3
list1 = [91, 41, 14, 53, 28, 49, 8, 42, 40, 21, 99, 76, 50, 54, 33, 88, 43, 26, 16, 32]
samenums = [ ]
list2 = [21, 2, 81, 67, 68, 80, 65, 52, 16, 32, 45, 44, 74, 98, 27, 3, 97, 23, 22, 38]
for i in list1:
    for j in list2:
        if i==j:
            samenums.append(i)
from random import randint

print(list1)
print(list2)
print(samenums)
#Task 4
list2 = [ ]
list1 = [ ]
for i in range(25):
    list1.append(randint(1, 100))
    list2.append(randint(1,100))
    if i not in list2:
        list2.append(i)
list2.sort()
print(list2)
#Task 5
names = ["Kim Jon Un", "Tim Cook", "Bill Gates", "Steve Jobless", "Donald J. Trump", "Vladimir Putin", "Michael Jackson"]
times = [ 123.42, 67.15, 80.70, 118.40, 99.95, 68.22, 71.51]
for j in range(len(times)-1):
    if times[j] > times[j+1]:
        times[j], times[j+1] = times[j+1], times[j]
        names[j], names[j+1] = names[j+1], names[j]
print(names)
print(times)



