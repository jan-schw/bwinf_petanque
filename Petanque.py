import random

UPPER_BOUND = 13
LOWER_BOUND = 1

def get_numbers_horizontal():
    line = "    "
    for i in range(UPPER_BOUND):
        if i + 1 <= 10:
            line += "  " + str(i + 1)    #nur eine Ziffer braucht mehr Leerzeichen
        else:
            line += " " + str(i + 1)     #weil Zahl schon einen Platz mehr einnimmt
    return line

def get_current_line(index: int, field_to_print: list):
    if index + 1 < 10:
        current = str(index + 1) + "  |  "
    else:
        current = str(index + 1) + " |  "

    for ii in range(UPPER_BOUND):
        current += field_to_print[index][ii] + "  "
    current += "|"
    return current

#fancy method for printing the playing field
def print_field(field_to_print: list):
    numbers_horizontal = get_numbers_horizontal()
    print(numbers_horizontal)

    border = "    -----------------------------------------"
    print(border)

    for i in range(UPPER_BOUND):
        current = get_current_line(i, field_to_print)
        print(current)

    print(border)

#create random target coordinates
def get_initial_coordinates():
    return random.randint(LOWER_BOUND - 1, UPPER_BOUND - 1), random.randint(LOWER_BOUND - 1, UPPER_BOUND - 1)

def create_initial_array():
    return [["-" for i in range(UPPER_BOUND)] for j in range(UPPER_BOUND)]

def add_orthogonal(target_coordinate, input_coordinate):
    orthogonal = 0

    print("target {}, input {}".format(target_coordinate, input_coordinate))
    if target_coordinate != input_coordinate:
        orthogonal = random.randint(0, 1)
        if target_coordinate < input_coordinate:
            orthogonal *= -1

    if input_coordinate + orthogonal < LOWER_BOUND or input_coordinate + orthogonal > UPPER_BOUND:
        orthogonal = 0

    print("Threw with orthogonal {}".format(orthogonal))
    return orthogonal

#symbol is being pushed from its position x,y from side with orthogonal
def push(x, y, side, orthogonal, symbol):
    new_x, new_y = x, y

    match side:
        case "left":
            new_y += orthogonal
            new_x += 1
        case "right":
            new_y += orthogonal
            new_x -= 1
        case "bottom":
            new_y -= 1
            new_x += orthogonal
        case "top":
            new_y += 1
            new_x += orthogonal

    #if new coordinates valid, replace and check for new push
    if LOWER_BOUND <= new_y < UPPER_BOUND and LOWER_BOUND <= new_x < UPPER_BOUND:
        target_symbol = arr[new_y][new_x]
        arr[new_y][new_x] = symbol

        if target_symbol != "-":
            print("Landed on %s" % target_symbol)
            push(new_x, new_y, side, orthogonal, target_symbol)

    #coordinates invalid and X means target is off the map
    elif symbol == "X":
        print("Target has been pushed off the board! Draw!")
        exit()

def get_orthogonal(input_coordinate):
    orthogonal = random.randint(-1, 1)

    if input_coordinate + orthogonal < LOWER_BOUND or input_coordinate + orthogonal > UPPER_BOUND:
        orthogonal = 0

    print("Threw with orthogonal {}".format(orthogonal))
    return orthogonal

def get_throw_coordinates(edge, coordinate):
    # go from 1-13 to 0-12 due to zero indexed arrays
    final_x, final_y = coordinate - 1, coordinate - 1
    force = random.randint(0, 5)
    orthogonal = get_orthogonal(coordinate)

    match edge:
        case "left":
            final_y += orthogonal
            final_x = force
        case "right":
            final_y += orthogonal
            final_x = 12 - force
        case "bottom":
            final_y = 12 - force
            final_x += orthogonal
        case "top":
            final_y = force
            final_x += orthogonal

    print("Threw with force {}".format(force))
    return final_x, final_y, orthogonal

def throw(edge, input_coordinate, player):
    final_x, final_y, orthogonal = get_throw_coordinates(edge, input_coordinate)
    target_symbol = arr[final_y][final_x]

    # NEU: Wenn Zielfeld nicht leer ist, alte Kugel um 1 Feld verschieben
    if target_symbol != "-":
        print("Landed on %s" % target_symbol)
        push(final_x, final_y, edge, orthogonal, target_symbol)

    arr[final_y][final_x] = player


def get_coordinates_from_player(): #hier habe ich den Exit eingebaut und auch wenn der Player nicht eine Koordinate mit 1 oder 13 wählt
    print("Choose your throwing point wisely. First choose an edge to throw from, then a coordinate between 1 and 13!")
    print("(Type 'q' to quit the game)")

    while True:
        edge = input("Choose edge (top/bottom/left/right): ").strip().lower()
        if edge == "q":
            return None, None, None

        if edge not in ("top", "bottom", "left", "right"):
            print("Invalid edge. Please enter top, bottom, left or right. Try again:")
            continue

        if edge in ("top", "bottom"):
            coord_input = input("Choose column (horizontal 1 - 13): ").strip().lower()
        else:
            coord_input = input("Choose row (vertical 1 - 13): ").strip().lower()

        if coord_input == "q":
            return None, None, None

        try:
            coord = int(coord_input)
        except ValueError:
            print("Invalid input. Please enter a whole number (1 - 13). Try again:")
            continue

        if not (LOWER_BOUND <= coord <= UPPER_BOUND):
            print("Number must be between 1 and 13. Try again:")
            continue
        return edge, coord

def count_symbol(target_x, target_y, symbol):
    count = 0

    for i in range(target_x - 1, target_x + 2):
        for j in range(target_y - 1, target_y + 2):
            if 0 <= i <= 12 and 0 <= j <= 12:
                if arr[i][j] == symbol:
                    count += 1
    return count

def get_current_player(round_count):
    if count % 2 == 0:
        player = "1"

    else:
        player = "2"
    return player

def print_result(number_of_ones, number_of_twos):
    if number_of_ones == number_of_twos:
        print("Equal number of points, draw!")
    elif number_of_ones > number_of_twos:
        print("Player 1 wins!")
    else:
        print("Player 2 wins!")

def get_target_coordinates_at_end():
    for i in range(0, len(arr)):
        for j in range(0, len(arr[i])):
            current = arr[i][j]
            if current == "X":
                return i, j
    return -1,-1

print("Time for Petanque!")

number_rounds = int(input("Choose a number of rounds! "))
print("wow so many rounds! %d" % number_rounds)

arr = create_initial_array()
target_x,target_y = get_initial_coordinates()
arr[target_x][target_y] = "X"
print_field(arr)

count = 0
while count / 2 < number_rounds:
    current_player = get_current_player(count)
    print("Turn player " + current_player + "!")

    edge, player_coordinate = get_coordinates_from_player()

    if edge is None:
        print("Game exited.")
        break

    throw(edge, player_coordinate, current_player)
    print_field(arr)
    count += 1
    print(f"count is {count}, wanted number of rounds is {number_rounds}")

print("---------------------------------------------------------")
print("End of game! Results:")

target_x, target_y = get_target_coordinates_at_end()
number_of_ones = count_symbol(target_x, target_y, "1")
number_of_twos = count_symbol(target_x, target_y, "2")

print(f"Points Player 1: {number_of_ones}")
print(f"Points Player 2: {number_of_twos}")

print_result(number_of_ones, number_of_twos)