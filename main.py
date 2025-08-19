import random

n = random.randint(1, 100)

a = -1
gusses = 1

while(a != n):

    a = int(input("Gusses the Number: "))

    if(a > n):
        print("Gusses a Lower Number")
        gusses += 1

    elif(a < n):
        print("Gusses a Higher Number")
        gusses += 1

print(f"You have gussed the number {n} correctly in {gusses} attempts.")