from player import Player
from gameTime import check_time

saw_pants_flashback = False
saw_shoe_flashback = False
saw_flag_flashback = False
saw_ready_flashback = False


def check_flashbacks(player: Player) -> None:
    global saw_pants_flashback, saw_shoe_flashback, saw_flag_flashback, saw_ready_flashback

    if player.hasPants() and not saw_pants_flashback:
        saw_pants_flashback = True
        print("\n*******************************************************************")
        print("[FLASHBACK: The Farmer Incident]")
        print("A painful migraine hits you as a memory from last night resurfaces...\n")
        print("You remember sprinting out of Uptown at 2:00 AM, screaming about")
        print(
            "group projects, and aggressively [CENSORED BY MIAMI UNIVERSITY] on the")
        print("Farmer School of Business seal while Dr. Ferrenberg watched from a bush.")
        print("Honestly, losing your pants was the most dignified part of that night.")
        print("\nThe memory fades, leaving you with deep regret and your pants.")
        print("*******************************************************************\n")
        check_time()

    elif player.hasShoe() and not saw_shoe_flashback:
        saw_shoe_flashback = True
        print("\n*******************************************************************")
        print("[FLASHBACK: The Alleyway Sprint]")
        print("Your vision blurs as another repressed memory forces its way out...\n")
        print("You were running behind Uptown, one shoe missing, trying to outrun")
        print("your crippling student debt and a seven foot trench-coated Hat Man.")
        print(
            "Right before vaulting a dumpster, you yelled '[CENSORED BY MIAMI UNIVERSITY]'")
        print("at three pairs of glowing eyes. Bold strategy. Terrible execution.")
        print("\nThe memory fades, snapping you back to reality. With your shoe on,")
        print("you're ready to go.")
        print("*******************************************************************\n")
        check_time()

    elif player.hasFlag() and not saw_flag_flashback:
        saw_flag_flashback = True
        print("\n*******************************************************************")
        print("[FLASHBACK: High Street Regrets]")
        print("A cold sweat breaks out on your neck as last night comes into focus...\n")
        print("You remember stumbling past a fancy house, trying to jam a")
        print(
            "Chekhov's [CENSORED BY MIAMI UNIVERSITY] into the wall while crying")
        print("about your GPA, before passing out face-down in the dirt.")
        print("At least nobody from admissions saw you. Probably.")
        print("\nThe memory fades, snapping you back to Uptown.")
        print("*******************************************************************\n")
        check_time()

    elif (
        player.hasPants()
        and player.hasShoe()
        and player.hasFlag()
        and not saw_ready_flashback
    ):
        saw_ready_flashback = True
        print("\n*******************************************************************")
        print("[FLASHBACK: The Reason You're Suffering]")
        print("Everything finally clicks, and honestly you wish it hadn't...\n")
        print("You weren't just blacked out in Uptown, you were trying to turn in your")
        print("BUS 302 Take Home Exam before President Crawford failed you and had you")
        print("[CENSORED BY MIAMI UNIVERSITY] in front of the whole campus.")
        print("You have your clothes and the key. Time to go back to the house.")
        print("\nThe memory fades, snapping you back to reality.")
        print("*******************************************************************\n")
        check_time()
