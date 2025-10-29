
def move_right(pos):

    right_rotation_output = {
      "N": "W",
      "W": "S",
      "S": "E",
      "E": "N"
    }
    return (pos[0], pos[1], right_rotation_output[pos[2]])
    
def move_left(pos):

    left_rotation_output = {
      "N": "E",
      "W": "N",
      "S": "W",
      "E": "S"
    }
    return (pos[0], pos[1], right_rotation_output[pos[2]])


def move_forward(pos, grid):
    
    temp_pos = pos
    
    if pos[2] == "N":
        temp_pos[1] = temp_pos[1] + 1

    elif pos[2] == "S":
        temp_pos = temp_pos[1] - 1
    
    elif pos[2] == "W":
        temp_pos = temp_pos[0] + 1
    
    elif pos[2] == "E":
        temp_pos = temp_pos[0] - 1
        







