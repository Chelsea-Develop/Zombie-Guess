
import random

level = 1
health = 5
score = 0 
high_score = 0
while True:
    print("-------------🧟 ZOMBIE GUESS--------------".center(125)) 
    print("1.Start Game 🩸".center(125))
    print("2.How To Play 🎮".center(125))
    print("3.High score 🕹️".center(125))
    print("4.Exit 😭".center(125))
    print("------------------------------------------".center(125))

    choice = int(input("Enter your choice : "))

    if choice == 1:
        while health > 0:
            adad = random.randint(1, level * 10)

            print("Welcome To Your Nightmare".center(100))
            print("----------------------------".center(100))

            print("YOU : The zombie is approaching 😱.".center(100))
            print("........".center(100))
            print("Zombie : Guess the number or you'll die.".center(100))
            print("number range : 1 to", level * 10)

            while True:
                hads = int(input("Enter your guess number : "))

                if hads == adad:
                    print("you guess!!!!! , you kill Zombie")
                    print("Lets Fight to Stronger Zombie.")

                    level += 1
                    health += 2
                    score += 100
                    print("your score : " ,score) 
                   
                    print("Health:", health)
                    break

                elif hads > adad :
                        print("your choice is bigger than num")

                elif hads < adad:
                        print("your choice is smaller than num ")

                if hads != adad :  

                
                    print("you hurt by Zombie!!!")
                    health -= 1
                    score -= 20
                    print("Health remaining:", health)
                    print("your score :",score)

                if health == 0:
                        print("you Killed by Zombie!!! , the number is :", adad)
                        print("🩸🩸🩸🩸🩸🩸🩸🩸🩸🩸")
                        print("your final score :",score)
                        if score > high_score :
                             high_score = score
                             print(".......................🏆 NEW HIGH SCORE!.......................")
                        else : 
                             print("High score :",high_score)
                        print("game over")
                        break

        health = 5
        level = 1
        score = 0

    elif choice == 2:
        print("------------- HOW TO PLAY -------------")
        print("1. You start with 5 health points.")
        print("2. Guess the zombie's secret number.")
        print("3. Every wrong guess costs 1 health point.")
        print("4. A correct guess kills the zombie and restores 2 health points.")
        print("5. Each new level has a bigger number range.")
        print("6. If your health reaches 0, GAME OVER!")
        print("7. Killing a zombie gives you 100 points.")
        print("8. Every wrong guess costs you 20 points.")
        print("---------------------------------------")

    elif choice == 3:
         print("Your high score is : ",high_score)


    elif choice == 4:
        print("Thanks for playing!")
        print("See you next time, Survivor!")
        break

    else:
        print("your choice is incorrect")
