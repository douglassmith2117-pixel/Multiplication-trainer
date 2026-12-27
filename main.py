#=====================================MULTIPLICATION TRAINER==========================================

print("=============================================================================================\n"
      "MULTIPLICATION TRAINER 3️⃣   ✖  4️⃣  ➡  1️⃣  2️⃣ \n"
      "==============================================================================================")

import random as rd

# FUNCTIONS

# calculates multiplication between two numbers
def multiply(a, b): 
    return a * b

# difficulties
def easy(): # one difficulty prototype for the time being
    global minimum_number, maximum_number, question_limit,score_gain,score_loss 
    minimum_number, maximum_number = 1, 10
    question_limit = 5
    score_gain , score_loss = 2, 1

def medium():
    global minimum_number, maximum_number, question_limit,score_gain,score_loss 
    minimum_number, maximum_number= 5, 20
    question_limit = 10
    score_gain , score_loss= 4, 2 

def hard():
    global minimum_number, maximum_number, question_limit,score_gain,score_loss 
    minimum_number, maximum_number = 10, 50
    question_limit = 20
    score_gain , score_loss,  = 6, 3

# calculates a percentage accuracy
def calculate_accuracy(correct_answer,total_questions):
     return round((correct_answer / total_questions)*100, 1)

# prints the difficulties available in the game
def display_difficulty_menu():
    print("\n"
            "DIFFICULTY:\n"
            "1.Easy   ----> 5 Questions. \n" 
            "2.Medium ----> 10 Questions. \n"
            "3.Hard   ----> 20 Questions. \n")

# displays the players performance in the game
def display_results():
    
    print(f"{player_name}'s Stats \n" 
        f"Total questions:{question_limit} \n"
        f"Correct answers:{correct} \n"
        f"Incorrect answers:{incorrect} \n"
        f"Percentage accuracy:{calculate_accuracy(correct, question_limit)}% \n"
        f"Score:{score}\n")

# SOME NECESSITIES(modules,variables and initializers)

keep_playing = "yes"
player_name = input("Enter your name:")


# MAIN PROGRAM

while keep_playing == "yes":
    correct = 0
    incorrect = 0
    score = 0
    try:
        display_difficulty_menu()

        difficulty = int(input("Select a difficulty:"))
        if difficulty not in [1, 2, 3]: 
            print("Error, difficulty not found.")
            continue
        elif difficulty == 1: 
            easy() 
        elif difficulty == 2:
            medium()
        elif difficulty == 3:
            hard()

    except ValueError:
        print("Error thats not a valid difficulty:")
        continue

    for question_number in range(1,question_limit + 1): # Outer loop controling the series of questions

        
        first_number = rd.randint(minimum_number, maximum_number)  
        second_number = rd.randint(minimum_number, maximum_number)
        correct_answer = multiply(first_number, second_number) 
        
        while True:
            try:
                print(f"Q{question_number}.What is  {first_number} ✖ {second_number}?")
                player_answer = int(input("Your answer:")) 
                break
            except ValueError:
                print("Error,thats not a number. \n")
                

        if player_answer != correct_answer:
            print(f"Incorrect! the correct answer was {correct_answer} \n")
            incorrect += 1
            if score > 0:
                score -= score_loss
            
        else:
            print("Correct! Well done. \n")
            score += score_gain
            correct += 1

    display_results()

    while True:
        keep_playing = input("Do you replay? (yes or no):").lower() # Yes this controlls the question i want to repeat ,better add it to the previous project
        if keep_playing not in ["yes", "no"]: 
            print("invalid input")
            continue

        break

    if keep_playing == "no":
        print(f"{player_name} ended the game.")
        break

