# time should be set to 1700 intially so that we can give the player a fair amount of actions
import sys
import time

TOTAL_TIME = 1700
start_time = time.time()
first_seen = False
second_seen = False


def check_time() -> None:
    global first_seen, second_seen

    remaining = TOTAL_TIME - int(time.time() - start_time)

    if remaining <= 0:
        endgame()
    elif remaining <= 425 and not second_seen:
        second_seen = True
        secondSighting()
    elif remaining <= 850 and not first_seen:
        first_seen = True
        firstSighting()


def firstSighting() -> None:
    print("\n--- Half Time (850s Left) ---")
    print("You start to feel your head spin.\n")
    print("You visions starts to blurr.\n")
    print("A hatted silhouetted  is breifly visible.\n")
    print("the spining room slows to a stop and you regain your footing.\n")


def secondSighting() -> None:
    print("\n--- Quarter Time (425s Left) ---")
    print("A cold chill shoots down your spine as your watch ticks louder.")
    print("From the corner of your eye, the tall trench coated figure is much closer now.")
    print("Three pairs of glowing eyes blink at once before vanishing into the shadows.\n")


def endgame() -> None:
    print("Your head begins to feal fuzzy.\n")
    print("You feel your vision start to grow darker.\n")
    print("As you peer into the growing darkeness shrouding yor vision.\n")
    print("You start to see a prestine hatted figure which begins stepping closer.\n")
    print("Three trollish faces stacked a top each other.\n")
    print("You know they've come for you as they reach out there hands and. . .\n")
    print("THIS LINE WAS REDACTED BY MIAMI UNIVERSITIES CODE OF CONDUCT.\n")
    print("as you think it is the end they separate THIS LINE WAS REDACTED BY MIAMI UNIVERSITIES CODE OF CONDUCT.")
    print(".....THE END")
    print("======================================================================================================")
    print("\n Would you like to play again? [Y/N]\n")    
    answer = input().strip().upper()
    return answer == "Y"


def help_command() -> None:
    print("\n--- HELP MENU ---")
    print("Enter one of the listed numbers to choose your option.")
    print("For more guidance, view Miami University's Student Code of Conduct at:")
    print("https://miamioh.edu/policy-library/students/student-code-of-conduct/\n")


def check_watch() -> None:
    remaining = max(0, TOTAL_TIME - int(time.time() - start_time))
    minutes = remaining // 60
    seconds = remaining % 60

    print("\n--- TIME CHECK ---")
    print(
        f"Time left: {minutes}m {seconds:02d}s before the Hat Man catches up.")

    if remaining <= 425:
        print(
            "Your hands are shaking. You feel three pairs of eyes watching your every move.")
    elif remaining <= 850:
        print("The watch face blurs slightly. You shouldn't waste much more time.")
    else:
        print("You're still on the clock probably best not to loiter in Uptown.")
    print("-------------------\n")

# Kept just incase you still need it but if it's good to delete just go ahead!


def completeAction(current_time) -> int:
    current_time -= 50

    if current_time <= 0:
        endgame()

    if current_time == 850:
        firstSighting()
    return current_time

# Kept just incase you still need it but if it's good to delete just go ahead!


def checkTime(current_time: int) -> int:
    print(current_time)
    return current_time
