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

def throw(margin, input_x, input_y, player):
    force = random.randint(0, 5)
    #orthogonal = random.randint(0, 1)

    #go from 1-13 to 0-12 due to zero indexed arrays
    final_x, final_y = input_x - 1, input_y - 1
    dir_x, dir_y = 0, 0   # merkt sich die Wurfrichtung für späteres Kugel verschieben

    #throwing from top to bottom
    if margin == "top":
        dir_x = 1
        final_x += force
        final_y += add_orthogonal(target_y, input_y)

    #throwing from bottom to top
    elif margin == "bottom":
        dir_x = -1
        final_x -= force
        final_y += add_orthogonal(target_y, input_y)

    #throwing from left to right
    elif margin == "left":
        dir_y = 1
        final_x += add_orthogonal(target_x, input_x)
        final_y += force

    #throwing from right to left
    elif margin == "right":
        dir_y = -1
        final_x += add_orthogonal(target_x, input_x)
        final_y -= force

    # NEU: Wenn Zielfeld nicht leer ist, alte Kugel um 1 Feld verschieben
    if arr[final_x][final_y] != "-":
        push_x, push_y = final_x + dir_x, final_y + dir_y
        if 0 <= push_x < UPPER_BOUND and 0 <= push_y < UPPER_BOUND:
            arr[push_x][push_y] = arr[final_x][final_y]

    arr[final_x][final_y] = player

    print("Threw with force {}".format(force))

def get_coordinates_from_player(): #hier habe ich den Exit eingebaut und auch wenn der Player nicht eine Koordinate mit 1 oder 13 wählt
    print("Choose your throwing point wisely. One coordinate has to be 1 or 13, because you are throwing off the margin. The other one can be between 1 and 13:")
    print("(Type 'q' to quit the game)")
    while True:
        margin = input("Choose margin (top/bottom/left/right): ").strip().lower()
        if margin == "q":
            return None, None, None

        if margin not in ("top", "bottom", "left", "right"):
            print("Invalid margin. Please enter top, bottom, left or right. Try again:")
            continue

        if margin in ("top", "bottom"):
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

        # Setzt die Startkoordinaten passend zum gewählten Rand
        if margin == "top":
            return margin, LOWER_BOUND, coord
        elif margin == "bottom":
            return margin, UPPER_BOUND, coord
        elif margin == "left":
            return margin, coord, LOWER_BOUND
        elif margin == "right":
            return margin, coord, UPPER_BOUND

def validate_coordinates(input_x, input_y):
    valid = False
    if (input_x == LOWER_BOUND or input_x == UPPER_BOUND) and LOWER_BOUND <= input_y <= UPPER_BOUND:
        valid = True
    elif (input_y == LOWER_BOUND or input_y == UPPER_BOUND) and LOWER_BOUND <= input_x <= UPPER_BOUND:
        valid = True

    return valid

def get_current_player(round_count):
    if count % 2 == 0:
        player = "1"

    else:
        player = "2"
    return player

print("Time for Petanque!")

arr = create_initial_array()
target_x,target_y = get_initial_coordinates()
arr[target_x][target_y] = "X"
print_field(arr)

count = 0
while True:
    current_player = get_current_player(count)
    print("Turn player " + current_player + "!")

    margin, player_x, player_y = get_coordinates_from_player()

    if margin is None:                                          
        print("Game exited.")
        break

    is_valid = validate_coordinates(player_x, player_y)

    if is_valid:
        throw(margin, player_x, player_y, current_player)
        print_field(arr)
        count += 1
    else:
        print("Invalid coordinates!")
        continue