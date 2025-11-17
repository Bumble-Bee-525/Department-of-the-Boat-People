# Imports modules that are used in the program
import math
import sys
from random import randint
import heapq


# Prints the instructions if the player wants
def print_instructions():
    print("S O N A R !\n\nWould you like to view the instructions? (yes/no)")
    if (input().lower() != "yes"):
        return
    print('''
        Instructions:
        You are the captain of the Simon, a treasure-hunting ship. Your current mission
        is to use sonar devices to find three sunken treasure chests at the bottom of
        the ocean. But you only have cheap sonar that finds distance, not direction.

        Enter the coordinates to drop a sonar device. The ocean map will be marked with
        how far away the nearest chest is, or an X if it is beyond the sonar device's
        range. For example, the C marks are where chests are. The sonar device shows a
        3 because the closest chest is 3 spaces away.

                      1         2         3
            012345678901234567890123456789012

            0 ~~~~`~```~`~``~~~``~`~~``~~~``~`~ 0
            1 ~`~`~``~~`~```~~~```~~`~`~~~`~~~~ 1
            2 `~`C``3`~~~~`C`~~~~`````~~``~~~`` 2
            3 ````````~~~`````~~~`~`````~`~``~` 3
            4 ~`~~~~`~~`~~`C`~``~~`~~~`~```~``~ 4

            012345678901234567890123456789012
                      1         2         3
        (In the real game, the chests are not visible in the ocean.)
        
        Press enter to continue...''')
    input()
    
    print('''
        When you drop a sonar device directly on a chest, you retrieve it and 
        the other sonar devices update to show how far away the next nearest chest 
        is. The chests are beyond the range of the sonar device on the left, so it 
        shows an X.

                      1         2         3
            012345678901234567890123456789012

            0 ~~~~`~```~`~``~~~``~`~~``~~~``~`~ 0
            1 ~`~`~``~~`~```~~~```~~`~`~~~`~~~~ 1
            2 `~`X``7`~~~~`C`~~~~`````~~``~~~`` 2
            3 ````````~~~`````~~~`~`````~`~``~` 3
            4 ~`~~~~`~~`~~`C`~``~~`~~~`~```~``~ 4

            012345678901234567890123456789012
                      1         2         3

        The treasure chests don't move around. Sonar devices can detect treasure chests
        up to a distance of 9 spaces. Try to collect all 3 chests before running out of
        sonar devices. Good luck!
        Press enter to continue...''')
    input()


# Uses the distance formula to find the distance between two items
def distance(item1, item2):
    return int(math.sqrt((item1.x - item2.x)**2 + (item1.y - item2.y)**2) + 0.5)


# Class for a chest object
class Chest():
    # Variables: x coord, y coord, list of indexes in sonar list
    # The indexes in the sonar list say which sonars are detecting this chest
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.sonar_list = []
    
    
    def __str__(self):
        return f"x: {self.x}, y: {self.y}\ndistances: {self.sonar_list}"
    

# Class for a sonar object
class Sonar():
    # Varialbes: x coord, y coord, distances from chests (minheap object)
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.distances = []
        heapq.heapify(self.distances)
    
    
    def __str__(self):
        return f"x: {self.x}, y: {self.y}\ndistances: {self.distances}"


# Randomly generates 3 unique chests around the board
def make_chests():
    chests = []
    
    taken = []
    for i in range(3):
        x_coord = randint(0, 59)
        y_coord = randint(0, 14)
        if (x_coord, y_coord) in taken:
            i -= 1
            continue
        else:
            taken.append((x_coord, y_coord))
            chests.append(Chest(x_coord, y_coord))
    
    return chests


# Makes a new sonar at the specified position
# Returns none if nothing is found
# Returns the chest object that was found if the position was the same
def add_sonar(x, y, chests, index, sonars):
    sonar = Sonar(x, y)
    found = None
    for chest in chests:
        dist = distance(chest, sonar)
        if dist <= 9:
            chest.sonar_list.append(index)
            if dist == 0:
                found = chest
            heapq.heappush(sonar.distances, distance(chest, sonar))
    
    sonars[index] = sonar
    return found


# Prints the game board including row and column numbers
def print_board(board, sonars):
    for sonar in sonars:
        if sonar == None:
            pass
        elif len(sonar.distances) != 0:
            board[sonar.y][sonar.x] = sonar.distances[0]
        else:
            board[sonar.y][sonar.x] = "X"
    
    print("""             1         2         3         4         5
   012345678901234567890123456789012345678901234567890123456789""")
    i = 0
    for row in board:
        print(f" {i} " if i < 10 else f"{i} ", end="")
        for letter in row:
            print(letter, end="")
        print(f" {i}")
        i += 1
    print("   012345678901234567890123456789012345678901234567890123456789")
    print("             1         2         3         4         5")


# Reads the users input and makes sure it is formatted right
# Quits the program if "quit" is entered
def get_input(moves):
    while True:
        coords = input().lower().strip()
        if coords == "quit":
            print("Thanks for playing! ")
            sys.exit()
        
        if not(3 <= len(coords) <= 5) or (coords[1] != " " and coords[2] != " "):
            print("Enter a number from 0 to 59, a space, then a number from 0"
                  + " to 14.")
            continue
        
        try:
            if coords[1] == " ":
                x = int(coords[0])
                y = int(coords[2:])
            else:
                x = int(coords[0:2])
                y = int(coords[3:])
            
            if not (0 <= x <= 57) or not (0 <= y <= 14):
                raise ValueError
        except ValueError:
            print("Enter a number from 0 to 59, a space, then a number from 0"
                  + " to 14.")    
            continue
        
        return x, y


# Prints the win text for when the player wins
def win():
    print("You found all the hidden treasure chests! You win!")


# Prints the lose text for when the player loses
def lose():
    print("You ran out of sonars. You lose.")


# Game loop
def game():
    found = 0
    sonar_counter = 0
    
    chests = make_chests()
    sonars = [None for i in range(20)]
    moves = set()
    
    print_instructions()
    
    board = [["~" if randint(0, 1) == 0 else "'" for i in range(60)] for j in range(15)]
    
    print_board(board, sonars)
    print(f"You have {20 - sonar_counter} sonar device(s) left. "
              + f"{3 - found} treasure chest(s) remaining.")
    
    while True:
        # Get coordinate input
        x, y = get_input(moves)
        
        find = False
        
        make_sonar = add_sonar(x, y, chests, sonar_counter, sonars)
        if make_sonar != None:
            find = True
            for index in make_sonar.sonar_list:
                heapq.heappop(sonars[index].distances)
                
            chests.remove(make_sonar)
        
        print_board(board, sonars)
        
        if find:
            print("You found a sunken treasure chest")
            found += 1
            if found == 3:
                win()
                break
            elif sonar_counter == 19:
                lose() 
                break
        if len(sonars[sonar_counter].distances) == 0:
            print("Sonar did not detect anything")
        else:
            print("Treasure detected at a distance of "
                  + f"{sonars[sonar_counter].distances[0]} from the sonar "
                  + "device")
        
        sonar_counter += 1
        
        print(f"You have {20 - sonar_counter} sonar device(s) left. "
              + f"{3 - found} treasure chest(s) remaining.")
        print("Where do you want to drop the next sonar device? (0-59 0-14)"
              + " (or type quit)")

    
    print("Would you like to play again? (yes/no)")
    return input().lower == "yes"

while game():
    pass