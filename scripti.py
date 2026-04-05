import os
import sys
import random
import math
import time

username = input("username: ")
password = input("password: ")
print("_________________________")

if username == username:
    os.system("cls" if os.name == "nt" else "clear")
    print("===============================")
    print(f"H >you are logged in as   {username} < H")
    print("===============================")
    print("WELCOME " + username + ", TO Py script!")

    if password == "passkey":
        while True:   
             print("_________________________")
             print("========.M.E.N.U.========")
             print("pas_gen") 
             print("bad_working_virus")
             print("games")
             print("calculator")
             print("about")
             print("exit")
             print("__________________________")

             app = input("enter program name: ")

             if app == "pas_gen":
                os.system("cls" if os.name == "nt" else "clear")
                print("_________________")
                print("PASSWORD GENERATED")

                comma_list = ["!", "@", "#", "$", "^", "&", "*", "(", "+", "/", "?" , ","]
                alphabet_list = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", 
                "w", "x", "y", "z"]

                password_chars = []

                for i in range(25): 
                    choice = random.randint(1, 3)
                    if choice == 1:
                        random_index = random.randint(0, len(alphabet_list) - 1)
                        password_chars.append(alphabet_list[random_index])
                    elif choice == 2:
                        random_index = random.randint(0, len(comma_list) - 1)
                        password_chars.append(comma_list[random_index])
                    else:
                        password_chars.append(str(random.randint(1, 9)))

                generated_password = ''.join(password_chars)
                print("_________________")
                print("Generated Password:", generated_password)
                print("__________________________")
                input("press enter to return to the menu")

             elif app == "bad_working_virus":
                os.system("cls" if os.name == "nt" else "clear")
                print("ARE YOU SURE?")
                confirmation = input( Y/N )
                if confirmation == "y":
                    print("you asked for it" * 999)

             elif app == "games":
                os.system("cls" if os.name == "nt" else "clear")
                print("__________________")
                print("minething")
                print("painter")
                print("hangman")
                print("__________________")

                game_choice = input("Enter game name: ")

                if game_choice == "911_sim":
                    os.system("cls" if os.name == "nt" else "clear")
                    option_yes = "yes"
                    option_no = "no"
                    print("OPEN THE  DAMN DOOR THIS IS A HIJACK")
                    print(option_yes, option_no)
                    user_input = input()

                    if user_input == "no":
                       print("SAY GOODBYE TO YOUR DAMN PLANE")
                       for x in range(10, 0, -1):
                         time.sleep(1)
                         print(x)
                       print("kabooom " * 999)
                    elif user_input == "yes":
                      print("GOOD BOY")
                      print("press the enter bar to continue")
                      input()
                      print("*crashes the damn plane*")
                    else:
                      print("I DONT CARE! NOW KABOOM IN 10 SECONDS")
                      for x in range(10, 0, -1):
                        time.sleep(1)
                        print(x)
                      print("KABOOOM " * 999)

                elif game_choice == "minething":
                    C_PLAYER_MINE = "\033[93m"
                    C_WALL_MINE   = "\033[91m" 
                    C_DIRT_MINE   = "\033[90m" 
                    C_COIN_MINE   = "\033[92m" 
                    C_RESET_MINE  = "\033[0m"

                    def generate_level_mine(width, height, coin_chance=0.05):
                        new_map = []
                        for y in range(height):
                            row = []
                            for x in range(width):
                                if y == 0 or y == height-1 or x == 0 or x == width-1:
                                    row.append("H")
                                else:
                                    if random.random() < coin_chance:
                                        row.append("$")
                                    else:
                                        row.append("#")
                            new_map.append(row)
                        new_map[1][1] = " "
                        new_map[1][2] = " "
                        new_map[2][1] = " "
                        return new_map

                    WIDTH_MINE, HEIGHT_MINE = 20, 10
                    game_map = generate_level_mine(WIDTH_MINE, HEIGHT_MINE)
                    py_mine, px_mine = 1, 1
                    score_mine = 0

                    def draw_mine():
                        os.system('cls' if os.name == 'nt' else 'clear')
                        print(f"MINETHING | Score:  {score_mine} | Press 'R' for New Level | press q to quit.")
                        for y, row in enumerate(game_map):
                            line = ""
                            for x, char in enumerate(row):
                                if y == py_mine and x == px_mine: line += f"{C_PLAYER_MINE}@{C_RESET_MINE}"
                                elif char == "H": line += f"{C_WALL_MINE}H{C_RESET_MINE}"
                                elif char == "#": line += f"{C_DIRT_MINE}#{C_RESET_MINE}"
                                elif char == "$": line += f"{C_COIN_MINE}${C_RESET_MINE}"
                                else: line += " "
                            print(line)

                    while True:
                        draw_mine()
                        move = input("WASD to Mine: ").lower()
                        if move == 'r':
                            game_map = generate_level_mine(WIDTH_MINE, HEIGHT_MINE)
                            py_mine, px_mine = 1, 1
                            continue
                        elif move == 'q': 
                            os.system("cls" if os.name == "nt" else "clear")
                            break
                        ny, nx = py_mine, px_mine
                        if move == 'w': ny -= 1
                        elif move == 's': ny += 1
                        elif move == 'a': nx -= 1
                        elif move == 'd': nx += 1
                        if not (0 <= ny < len(game_map) and 0 <= nx < len(game_map[0])):
                            continue
                        target = game_map[ny][nx]
                        if target == "H":
                            continue
                        elif target == "#":
                            game_map[ny][nx] = " "
                        elif target == "$":
                            score_mine += 100
                            game_map[ny][nx] = " "
                        elif target == " ":
                            py_mine, px_mine = ny, nx

                elif game_choice == "painter":
                    C_WALL = "\033[0;33m"
                    C_BRUSH = "\033[0;30m"
                    C_RESET = "\033[0m"
                    def Generate_level(width, height):
                        map_data=[]
                        for y in range(height):
                            row = []
                            for x in range(width):
                                if y == 0 or y == height-1 or x == 0 or x == width-1:
                                    row.append("H")
                                else:
                                    row.append(" ")
                            map_data.append(row)
                        return map_data
                    WIDTH, HEIGHT = 50, 20
                    map_data = Generate_level(WIDTH, HEIGHT)
                    py, px = 1, 1
                    def draw():
                        os.system('cls' if os.name == 'nt' else 'clear')
                        print("PAINTER | E to paint, R to erase, Q to quit, M to erase everything.")
                        for y, row in enumerate(map_data):
                            line = ""
                            for x, char in enumerate(row):
                                if y == py and x == px:
                                    line += f"{C_BRUSH}@{C_RESET}"
                                elif char == "H":
                                    line += f"{C_WALL}H{C_RESET}"
                                elif char == "#":
                                    line += "#"
                                else:
                                    line += " "
                            print(line)
                    while True:
                        draw()
                        move = input("WASD to move: ").lower()
                        if move == "q":
                            os.system("cls" if os.name == "nt" else "clear")
                            break
                        if move == "m":
                            map_data = Generate_level(WIDTH, HEIGHT)
                            py, px = 1, 1
                            continue
                        ny, nx = py, px
                        if move == "w": ny -= 1
                        elif move == "s": ny += 1
                        elif move == "a": nx -= 1
                        elif move == "d": nx += 1
                        elif move == "e":
                            if map_data[py][px] == " ":
                                map_data[py][px] = "#"
                            continue
                        elif move == "r":
                            if map_data[py][px] == "#":
                                map_data[py][px] = " "
                            continue
                        if 0 <= ny < len(map_data) and 0 <= nx < len(map_data[0]):
                            if map_data[ny][nx] != "H":
                                py, px = ny, nx

                elif game_choice == "hangman":
                    hangman_art = {0: ("   ", "   ", "   "),
                                   1: (" o ", "   ", "   "),
                                   2: (" o ", " | ", "   "),
                                   3: (" o ", "/| ", "   "),
                                   4: (" o ", "/|\\", "   "),
                                   5: (" o ", "/|\\", "/  "),
                                   6: (" o ", "/|\\", "/ \\")}
                    words = ("apple", "tire", "fork", "tag", "banana", "sand", "car", 
                             "canada", "trip", "phantom", "trouble", "represent", "dash",
                             "trinity", "unity", "failing", "distribution", "galaxy")  

                    def display_stick(guessed_wrong):
                        print("_____")
                        for line in hangman_art[guessed_wrong]:
                            print(line)
                        print("_____")

                    def display_hint(hint):
                        print(" ".join(hint))

                    def display_answer(answer):
                        print(" ".join(answer))

                    def play_hangman():
                        answer = random.choice(words)
                        hint = ["_"] * len(answer)
                        guessed_wrong = 0
                        guessed_letters = set()
                        while True:
                            display_stick(guessed_wrong)
                            display_hint(hint)
                            guess = input("enter a letter: ").lower()
                            os.system("cls" if os.name == "nt" else "clear")
                            if len(guess) != 1 or not guess.isalpha():
                                print("error: enter a single letter")
                                continue
                            if guess in guessed_letters:
                                print(f"{guess} is already typed")
                                continue
                            guessed_letters.add(guess) 
                            if guess in answer:
                                for i in range(len(answer)):
                                    if answer[i] == guess:
                                        hint[i] = guess
                            else:
                                guessed_wrong += 1
                            if "_" not in hint:
                                display_stick(guessed_wrong)
                                display_answer(answer)
                                print("you won :) ")
                                break
                            elif guessed_wrong >= len(hangman_art) - 1:
                                display_stick(guessed_wrong)
                                display_answer(answer)
                                print("you lost :( ")
                                break
                        input("Press Enter to return to games menu:  ")
                    play_hangman()

             elif app == "calculator":
                os.system("cls" if os.name == "nt" else "clear")
                print("calculator or calculator+")
                calculator_type = input()

                if calculator_type == "calculator":
                    os.system("cls" if os.name == "nt" else "clear")
                    num1 = float(input("enter first number: "))
                    operator = input("enter operator (+, -, *, /): ")
                    num2 = float(input("enter second number: "))
                    if operator == "+":
                        result = num1 + num2
                        print(round(result, 3))
                    elif operator == "-":
                        result = num1 - num2
                        print(round(result, 3))
                    elif operator == "*":
                        result = num1 * num2
                        print(round(result, 3))
                    elif operator == "/":
                        result = num1 / num2
                        print(round(result, 3))
                    else:
                        print(f"{operator} is not a valid operator")
                elif calculator_type == "calculator+":
                    os.system("cls" if os.name == "nt" else "clear")
                    print("_________________")
                    print("pi= or e=")
                    print("_________________")
                    print("find a circle radius")
                    print("_________________")
                    print("find a triangle radius")
                    print("_________________")
                    choice = input()
                    if choice == "pi= or e=": 
                        print("choose pi or e")
                        math_choice = input()
                        if math_choice == "pi":
                            print(math.pi)
                        elif math_choice == "e":  
                            print(math.e)
                        else:
                            print("error")
                    elif choice == "find a circle radius":
                        os.system("cls" if os.name == "nt" else "clear")
                        radius = float(input("enter a radius of a circle "))
                        area = math.pi * pow(radius, 2)
                        print(f"the radius of a circle is:{round(area)}cm^2")
                    elif choice == "find a triangle radius":
                        os.system("cls" if os.name == "nt" else "clear")
                        a = float(input("enter side A:"))
                        b = float(input("enter side B:"))
                        c = math.sqrt(pow(a, 2) + pow(b, 2))
                        print(f"the hypotenuse (side C) is: {round(c, 3)}")

             elif app == "about":
                os.system("cls" if os.name == "nt" else "clear")
                print("a little python script for fun.")

             elif app == "exit":
                os.system("cls" if os.name == "nt" else "clear")
                print("Goodbye!")
                sys.exit()
    else:
        print("password incorrect.")
        sys.exit()
else:
    print("Invalid username.")
    sys.exit()
