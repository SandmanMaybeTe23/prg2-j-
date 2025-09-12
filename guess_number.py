from random import randint
point=0

def win():
    global number_of_guesses
    global player_guesses
    global matches
    global point
    global game

    matches=False
    print("_________________________________________________________________________________________________________")
    print("you win")
    if number_of_guesses == player_guesses:
       point+=3
    elif number_of_guesses > player_guesses:
        point+=2
    else:
        point+=1
    print(f" you have:{point}points")    
    play_again=input("do you wanna play again? [Y] or [N]").upper()
    if play_again =="N":

        
        game=False
    else:
        pass
            

    


    




    


def input_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print(" Please enter a valid number.")


print("Welcome to guess the number")

game=False
while True:
    print("_________________________________________________________________________________________________________")
    print("Welcome to guess the number")
    Ready=input("are you ready? [Y] or do you want some info [I]").upper()
    if Ready=="Y":
        game=True 
        print("_________________________________________________________________________________________________________")
    elif Ready == "I":
        print("")
    while game==True:
        print("_________________________________________________________________________________________________________")
        random_number=randint(1,10)
        number_of_guesses=input_int("how many guesses do you think you get the number??[1-10]")
        player_guesses=0
        matches=True
        print("_________________________________________________________________________________________________________")
        while matches==True:
            print("_________________________________________________________________________________________________________")
            guess=input_int("guess: ")
            player_guesses+=1
            if guess==random_number:
                win()
                print("_________________________________________________________________________________________________________")
            elif guess<random_number:
                print(f"{guess}<number")
                print("_________________________________________________________________________________________________________")
            else:
                print(f"{guess}>number")
                print("_________________________________________________________________________________________________________")



                
            
