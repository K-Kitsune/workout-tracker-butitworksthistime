from rich import print
import sys

class workout:

    def __init__(self, name):
        self.name = name


    def changeName(self, newName):
        self.name = newName

def mainMenu():
    print("***************************************\n"
        "Welcome! Please select an option:\n" 
        "1) Do a workout\n" \
        "2) Add a new workout\n" \
        "3) Stats\n" \
        "4) Exit\n" \
        "***************************************")

def doWorkout():
    print("Do workout loser")


def addWorkout():
    newWorkout = None
    done = False

    while not done:
        name = input("Name of the workout? (type exit to leave)\n")

        if name == "exit":
            return
        
        print(f"You want to add {name} as a new workout")
        correct = input("Is this correct? (Y/n) ")

        if correct == "Y" or correct == "y":
            newWorkout = workout(name)
            done = True
        else:
            pass
    return newWorkout

        
def stats():
    print("look at stats weirdo")


if __name__ == "__main__":

    print("ts pmo")
    
    while True:
        mainMenu()
        selection = input("")
        
        if selection == "1":
            doWorkout()
        elif selection == "2":
            addWorkout()
        elif selection == "3":
            stats()
        elif selection == "4":
            # option 4 is closing the program ez asf so just do it here
            sys.exit()
        else:
            print("Please enter a valid number.")
