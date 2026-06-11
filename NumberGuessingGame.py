import random
rand_num=random.randint(1,10)
guess_num=int(input("Enter a number between 1 to 10 : "))
while guess_num!=rand_num:
    if rand_num<guess_num:
        print("Too High")
    elif rand_num>guess_num:
        print("Too Low")
    guess_num=int(input("Enter a number between 1 to 10 : "))

print("Yeah You guessed the correct number!")


