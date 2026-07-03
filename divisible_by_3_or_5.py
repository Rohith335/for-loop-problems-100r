# 05. Generate a list of numbers from 1 to 100 using a for loop, then use another loop to print the numbers that are divisible by 3 or 5.
values=[]
for x in range(1,101):
    values.append(x)
for i in values:
    if i%3==0 or i%5==0:
        print("number divisible by 3 or 5: ", i)