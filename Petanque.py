import random

UPPER_BOUND: int = 13
LOWER_BOUND: int = 1

#fancy method for printing the playing field
def print_field(field_to_print: list):
    border = "-------------------------------------------"
    print(border)
    for i in range(UPPER_BOUND):
        current = "|  "
        for ii in range(UPPER_BOUND):
            current += field_to_print[i][ii] + "  "
        current += "|"
        print(current)
    print(border)

#create random goal coordinates
def get_initial_coordinates():
    return random.randint(LOWER_BOUND - 1, UPPER_BOUND - 1), random.randint(LOWER_BOUND - 1, UPPER_BOUND - 1)

def create_initial_array():
    return [["0" for i in range(UPPER_BOUND)] for j in range(UPPER_BOUND)]

def get_orthogonal(input_coordinate):
    orthogonal = random.randint(-1, 1)

    if input_coordinate + orthogonal < LOWER_BOUND or input_coordinate + orthogonal > UPPER_BOUND:
        orthogonal = 0

    print("Threw with orthogonal {}".format(orthogonal))
    return orthogonal

def get_throw_coordinates(side, coordinate):
    # go from 1-13 to 0-12 due to zero indexed arrays
    final_x, final_y = coordinate - 1, coordinate - 1
    force = random.randint(0, 5)
    orthogonal = get_orthogonal(coordinate)

    match side:
        case "l":
            final_y += orthogonal
            final_x = force
        case "r":
            final_y += orthogonal
            final_x = 12 - force
        case "b":
            final_y = 12 - force
            final_x += orthogonal
        case "t":
            final_y = force
            final_x += orthogonal

    print("Threw with force {}".format(force))
    return final_x, final_y, orthogonal

#symbol is being pushed from its position x,y from side with orthogonal
def push(x, y, side, orthogonal, symbol):
    new_x, new_y = x, y

    match side:
        case "l":
            new_y += orthogonal
            new_x += 1
        case "r":
            new_y += orthogonal
            new_x -= 1
        case "b":
            new_y -= 1
            new_x += orthogonal
        case "t":
            new_y += 1
            new_x += orthogonal

    #if new coordinates valid, replace and check for new push
    if LOWER_BOUND <= new_y < UPPER_BOUND and LOWER_BOUND <= new_x < UPPER_BOUND:
        target_symbol = arr[new_y][new_x]
        arr[new_y][new_x] = symbol

        if target_symbol != "0":
            print("Landed on %s" % target_symbol)
            push(new_x, new_y, side, orthogonal, target_symbol)

    #coordinates invalid and X means target is off the map
    elif symbol == "X":
        print("Target has been pushed off the board! Draw!")
        exit()



def throw(input_side, input_coordinate, player):
    final_x, final_y, orthogonal = get_throw_coordinates(input_side, input_coordinate)
    target_symbol = arr[final_y][final_x]

    arr[final_y][final_x] = current_player

    #check if push is required
    if target_symbol != "0":
        print("Landed on %s" % target_symbol)
        push(final_x, final_y, input_side, orthogonal, target_symbol)


def get_coordinates_from_player():
    print("What side do you want to throw from? l - left, r - right, b - bottom, t - top")
    input_side = str(input())
    print("Choose a coordinate between 1 and 13")
    input_coordinate = int(input())

    return input_side, input_coordinate

def validate_input(input_side, input_coordinate):
    valid_side = False
    valid_coordinate = False

    if input_side == "l" or input_side == "r" or input_side == "b" or input_side == "t":
        valid_side = True
    if LOWER_BOUND <= input_coordinate <= UPPER_BOUND:
        valid_coordinate = True

    return valid_side and valid_coordinate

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

    chosen_side, chosen_coordinate = get_coordinates_from_player()
    is_valid = validate_input(chosen_side, chosen_coordinate)

    if is_valid:
        throw(chosen_side, chosen_coordinate, current_player)
        print_field(arr)
        count += 1
    else:
        print("Invalid input!")
        continue