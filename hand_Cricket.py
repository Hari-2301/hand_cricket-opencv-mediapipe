import usr_input
import random
import os
import absl.logging

os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'
absl.logging.set_verbosity(absl.logging.ERROR)

print("Toss time")
print("User Choose odd or even")

choice = input("Enter your choice:").lower()
print("Show the number from 1 to 6 infront of your camera !!!")
usr = usr_input.get_usr_input()
print("User choice is:",usr)
cmp_choice = random.randint(1,6)
print("Computer choice is:",cmp_choice)

bat = ""

if ((usr + cmp_choice) % 2 == 0 and choice == "even") or ((usr + cmp_choice) % 2 == 1 and choice == "odd"):
    print("Player won the toss")
    usr_choice = input("Choose to bat or bowl:").lower()
    if usr_choice == "bat":
        bat = "usr"
    else:
        bat = "cmp"

else:
    print("Computer won the toss")
    lcmp = ["bat", "bowl"]
    ccmp = random.choice(lcmp)
    if ccmp == "bat":
        bat = "cmp"
    else:
        bat = "usr"

usr_runs = 0
cmp_runs = 0

while True:
    usr_num = usr_input.get_usr_input()
    cmp_num = random.randint(1,6)

    if usr_num == cmp_num:
        break

    else:
        if bat == "usr":
            usr_runs += usr_num
            print("Run scored by user is:",usr_runs)
            print("Number selected by computer is:",cmp_runs)
        else:
            cmp_runs += cmp_num
            print("Run scored by computer is:",cmp_runs)
            print("Number selected by user is:",usr_runs)

target = 0
if bat == "usr":
     print("Run scored by User :",usr_runs)
     print("Target for the Computer is :",usr_runs+1)
     target = usr_runs+1

else:
     print("Run scored by Computer :",cmp_runs)
     print("Target for the User is :",cmp_runs+1)
     target = cmp_runs+1

while True:
    usr_num = usr_input.get_usr_input()
    cmp_num = random.randint(1, 6)

    if usr_num == cmp_num:

        if usr_runs == cmp_runs:
            print("It's a draw")

        elif usr_runs > cmp_runs:
            print("User won the match")

        else:
            print("Computer won the match")
        break

    else:

        if bat == "usr":
            cmp_runs += cmp_num

            print("Run scored by computer is:",cmp_num)
            print("Number selected by user is:",usr_num)

            if cmp_runs >= target:
                print("Computer won the match")
                print("Runs scored by Computer is :",cmp_runs)
                break

        else:
            usr_runs += usr_num

            print("Run scored by user is:",usr_num)
            print("Number selected by computer is:",cmp_num)

            if usr_runs >= target:
                print("User won the match")
                print("Runs scored by User is :",usr_runs)
                break
