from player import Player
from gameTime import check_time, endgame, completeAction

def jaimison_room(player: Player) -> None:
    print("\n===================================================================\n")

    if player.hasShoe():
        print("Troll Jamieson: You've already answered my riddle.")
        print("\n===================================================================\n")
        return

    print("You follow the alleyway behind Uptown.")
    print("A mysterious figure emerges from the shadows.")
    print("His trollish features are off puting but you think you can make out a face.")
    print("Seeing the all too familiar soccer jersy, it comes to you in an instant!")
    print("This is none other than a trollish version of Professor Jamieson!")
    input("\n[Press enter to continue] ")
    print('')

    print("Professor Jamieson calmly holds up your missing left shoe.")
    print("Troll Jamieson: To get this back you'll need to answer my one little question.")

    attempts = 0
    max_attempts = 3

    while attempts < max_attempts:
        check_time()
        print("\nTroll Jamieson: What is the value of the squareroot(lim[x->-4] (x^2 - 16)/ (x-4))?")
        print("Type 4 to ask Jamieson a question.")
        answer = input("Your answer: ")

        try:
            validanswer = int(answer)
            
            if validanswer == 4:
                nope = input("Enter your question: ")
                print("\nThat's a good question!")
                attempts -= 1
                continue
            
            if validanswer == 0:
                print("\nTroll Jamieson's lips parse into a deep smile.")
                print("Troll Jamieson: Take your shoe.")
                
                player.setShoe(True)

                print("[Shoe has now been obtained]")
                print("Troll Jamieson: Run off now!")
                print("===================================================================\n")
                return 

            attempts += 1
            remaining = max_attempts - attempts

            if remaining > 0:
                print( f"Troll Jamieson: Incorrect. {max_attempts - attempts} attempts remaining.")

            if attempts >= max_attempts:
                print("\nTroll Jamieson: Out of attempts.")
                print("You see his figure start to morph into a tall lumpy troll")
                print("Three trollish faces peer out at you as you grabbed by the Hat Troll")
                print("\n===================================================================\n")
                endgame()
        except ValueError:
            attempts+=1
