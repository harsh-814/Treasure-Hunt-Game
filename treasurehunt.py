print("Welcome to Treasure Island. Your mission is to find the treasure.")
direction = input("Left or Right. L for left and R for right: ")
if direction == "R":
    print("Game Over!")
elif direction == "L":
    swim = input("Swim or Wait. S for Swim and W for Wait: ")
    if swim == "S":
        print("Game Over!")
    elif swim == "W":
        door = input("In Which door do you want's to go. R for Red, Y for Yellow and B for Blue: ")
        if door == "R":
            print("Game Over!")
        elif door == "B":
            print("Game Over!")
        else:
            print("You Win!")
