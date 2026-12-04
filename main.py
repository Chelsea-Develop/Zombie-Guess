
import random

level = 1
health = 5

while True:
    print("-------------🧟 ZOMBIE GUESS-------------")
    print("1.Start Game 🩸")
    print("2.How To Play 🎮")
    print("3.Exit 😭")
    print("------------------------------------------")

    choice = int(input("Enter your choice : "))

    if choice == 1:
        while health > 0:
            adad = random.randint(1, level * 10)

            print("Welcome To Your Nightmare")
            print("----------------------------")

            print("YOU : The zombie is approaching 😱.")
            print("........")
            print("Zombie : Guess the number or you'll die.")
            print("number range : 1 to", level * 10)

            while True:
                hads = int(input("Enter your guess number : "))

                if hads == adad:
                    print("you guess!!!!! , you kill Zombie")
                    print("Lets Fight to Stronger Zombie.")

                    level += 1
                    health += 2

                    print("Health:", health)
                    break

                else:
                    print("you hurt by Zombie!!!")
                    health -= 1
                    print("Health remaining:", health)

                    if health == 0:
                        print("you Killed by Zombie!!! , the number is :", adad)
                        print("🩸🩸🩸🩸🩸🩸🩸🩸🩸🩸")
                        print("game over")
                        break

        health = 5
        level = 1

    elif choice == 2:
        print("------------- HOW TO PLAY -------------")
        print("1. You start with 5 health points.")
        print("2. Guess the zombie's secret number.")
        print("3. Every wrong guess costs 1 health point.")
        print("4. A correct guess kills the zombie and restores 2 health points.")
        print("5. Each new level has a bigger number range.")
        print("6. If your health reaches 0, GAME OVER!")
        print("---------------------------------------")

    elif choice == 3:
        print("Thanks for playing!")
        print("See you next time, Survivor!")
        break

    else:
        print("your choice is incorrect")
