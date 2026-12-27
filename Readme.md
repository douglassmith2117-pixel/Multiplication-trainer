 # MULTIPLICATION TRAINER 8️⃣✖4️⃣➡3️⃣2️⃣
## Overview 🧾
This program is an interactive multiplication trainer that multiplies random numbers and evaluates the players answer and gives meaningfull feedback based on the players performance throughout the program.

## Features✨
- Genarates random numbers that multiply each other.
- Has a difficulty selection for a player to choose from Three difficulty levels.
- Numerical input validation occurs if the players gives invalid input.
- Evaluates the players answer to see if it matches the actuall answer of the two multiplied values.
- Tracks players performance and displays them at  at the end of the program with all the necesary stats which is a Final report.
- The stats of the player include player name, total questions, correct answers, incorrect answers, accuracy calculation and a score.
- A scoring system that gives a player points when the answer is correct and deducts points if the answer is incorrect.

## Tech Stack 🔨
- __Language__:Python
- __Standard library module__:random
- __Editor__:VS Code
- __External discrepencies__:None

## Installation📥

### Prerequisites
- Python 3 installed

### Running the project
1.Download or clone the repository
2.Navigate to the project directory
3.Run the following command

```bash 
python main.py
```

## Usage 💡

The player will notice the programs titleland will be prompted to give thier name.A difficulty list will then appear with another prompt asking you to select any from the list.Each difficulty has a set of attributes like score points, questions to be asked and a number range that variate from difficulty to difficutly.An error message is given if invalid input was stated.

Once the difficulty has been selected, the player now begins answering the questions asked.
answering correctly gives points whlie answering wrongly takes away points,and ive invalid input was stated, an error message is then given.When the questions have been answered(correct or not)
,a final report is then displayed showing all the necessary stats about the players perfomance at the end of program.

The player will the be asked if they want to continue the game or not.

## Project structures🌳:
```text
multiplication_trainer/
|_________ main.py
|_________ Readme.md
```

## Development Process🔄
I always begin with a rough blue print of the project in a very small scale like a seedling in my notebook,It began with making a welcome screen followed by prompting the user to guess the answer between two known intergers,defing a function that will calculate the correct answer and then comparing it to the players answer.
And just like that, you have a very basic multiplication trainer.From there i began complexfying its functionality and extending its structure(The sapling begins to grow with multiple branches but with one trunck(representing the overal or main idea,to ask the question,evaluate the answer and display it))
Some features in this project are similar to the features of the guessing game project in which it gave me enough ideas and experience to implement them.
But the other features such as:
- performance tracking
- program question logic
These ones are what stood out to me and had me thinking on who to implement them....
From the basic program i began adding loops to ask the number of questions according to difficulty,Replay the program if the player wants to and to handle errors.
Different functions were defined from different purposes such as :
- To  resign variables with the use of difficulty.
- To calculate the product of two intergers
- To calculate the percentage accuracy 
- To display parts of the main program.

We the go to necessities which is an initializer and the players_name input

The main program iuses a random modules to select random numbers in a specifics range according to the difficulty attributes that will be used to ask the question and calculate the product.
We then have a while loop that validates the replay system, them a statement that validates a selected difficculty which has a try block to handle errors.
After that comes an inner for loop that is reposible for the prompting question mechansim, this inner for loop has:
- an inner loop and statement that validates and  evaluates the players anwer.
The final part is outside the inner for loop(in the outer loop), a function that is called to display results and another inner loop that serves the replay mechanisim input.

## Lessons Learned🎓
- One thing i aready know but want to remind myself is not to be overwhelmed by the magitude of a program, Make the program basic and small enough thats impossible to not do and get me excited, then begin adding branches and watch the tree grow.
- some times to handle an error on a specific block of code in a loop needs it own loop to make sure it repeats the same exacts question or statement if invalid input is given(because without it ,the entire program restarts at the very begining of the outer loop)
- Take your time in building a project as well as testing every possible block to find a bug or wrong logic in the code(Youll thank yourself)
- Once everything is done ,have one final glance at your project and be proud at something youve created even though its messy....
- The main program, most of its parts can be functions, that makes it more easier to manage and maintain(but make sure to not turn everything or the entire program as a function)

## Areas for imporvement📈
- For now the only idea i have is to make the player see how many points they are acquiring and loosing every step of the quesition.

This program was vastly great to make ,dispite the errors and debuging i had to do to make it,i still loved what i was doing,(By the way this game was abit addictive and ive spents some time playing the easy and medium mode but not the hard mode though(alot of cognition there needed) ,i feel it increases some coginitive ability we have ,when ever i come through a question, i see numbers above me and how they dance around to form new numbers...)