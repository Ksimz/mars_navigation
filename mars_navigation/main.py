

class mars_planet:

    def __init__(self, x, y):
        self.max_x = x
        self.min_x = 0
        self.max_y = y
        self.min_y = y
        self.grid = []

    def initialise_grid():
        self.grid = [['-' for _ in range(y)] for _ in range(x)]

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


    def move_forward(pos):
        
        temp_pos = pos

        if pos[2] == "N":
            temp_pos[1] = temp_pos[1] + 1

        elif pos[2] == "S":
            temp_pos = temp_pos[1] - 1
        
        elif pos[2] == "W":
            temp_pos = temp_pos[0] + 1
        
        elif pos[2] == "E":
            temp_pos = temp_pos[0] - 1

        return temp_pos

    def  check_if_pos_off_grid(pos):

        if (pos[0] > self.max_x and pos[0] < self.min_x):
            return True
        
        if(pos[1] > self.max_y and pos[1] < self.min_y):
            return True
        
        return False

    def check_if_pos_has_scent(pos):

        if self.grid[pos[0]][pos[1]] == "*":
            return True
        
        return False

    def mark_pos_with_scent(pos):
        self.grid[pos[0]][pos[1]] = "*"



        







