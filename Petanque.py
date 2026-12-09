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

def add_orthogonal(input_coordinate):
    #orthogonal = 0

    #print("target {}, input {}".format(input_coordinate))
    #if target_coordinate != input_coordinate:
    orthogonal = random.randint(-1, 1)
        #if target_coordinate < input_coordinate:
            #orthogonal *= -1

    if input_coordinate + orthogonal < LOWER_BOUND or input_coordinate + orthogonal > UPPER_BOUND:
        orthogonal = 0

    print("Threw with orthogonal {}".format(orthogonal))
    return orthogonal

def throw(input_side, input_coordinate, player):
    force = random.randint(0, 5)
    #orthogonal = random.randint(0, 1)

    #go from 1-13 to 0-12 due to zero indexed arrays
    final_x, final_y = input_coordinate - 1, input_coordinate - 1
    #adjusted_coordinate = input_coordinate - 1

    #throwing from top to bottom
    # if input_x == LOWER_BOUND:
    #     final_x += force
    #     final_y += add_orthogonal(target_y, input_y)

    #throwing from bottom to top
    # elif input_x == UPPER_BOUND:
    #     final_x -= force
    #     final_y += add_orthogonal(target_y, input_y)

    #throwing from left to right
    # elif input_y == LOWER_BOUND:
    #     final_x += add_orthogonal(target_x, input_x)
    #     final_y += force

    #throwing from right to left
    # elif input_y == UPPER_BOUND:
    #     final_x += add_orthogonal(target_x, input_x)
    #     final_y -= force

    match input_side:
        case "l":
            final_y += add_orthogonal(input_coordinate)
            final_x = force
        case "r":
            final_y += add_orthogonal(input_coordinate)
            final_x = 12 - force
        case "b":
            final_y = 12 - force
            final_x += add_orthogonal(input_coordinate)
        case "t":
            final_y = force
            final_x += add_orthogonal(input_coordinate)


    arr[final_y][final_x] = player

    print("Threw with force {}".format(force))

def get_coordinates_from_player():
    print("What side do you want to throw from? l - left, r - right, b - bottom, t - top")
    input_side = str(input())
    print("Choose a coordinate between 1 and 13")
    input_coordinate = int(input())

    #input_x = int(input())
    #print("Choose y:")
    #input_y = int(input())
    #return input_x, input_y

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