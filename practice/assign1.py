# # import mymodule
# # import pymath
# # print(mymodule.greeting(pymath.person3["name"]))


# # import math
# # print(math.ceil(-12.54))
# # print(math.acos(0))
# # print(math.acos(-1))
# # print(math.comb(7,5))

# import random as ra

# cnum = ra.randrange(1,500)
# unum = int(input("Enter a number between 1 and 500: "))
# count = 1
# while unum != cnum:
#     if unum < cnum:
#         print("Too low! Try again.")
#     else:
#         print("Too high! Try again.")
#     unum = int(input("Enter a number between 1 and 500: "))
#     count += 1
# print("Congratulations! You've guessed the number.")
# print(f"It took you {count} attempts to guess the number.")


import os
os.chdir("C:/Users/nikhi/OneDrive/Desktop/Internship/practice")

i=1
for file in os.listdir():
    print(file)
    src = file
    dst = "assign" + str(i) + ".txt"
    os.rename(src, dst)
    i+=1

























