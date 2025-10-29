class MarsPlanet:

    def __init__(self, pos):
        self.max_x = pos[0]
        self.min_x = 0
        self.max_y = pos[1]
        self.min_y = 0
        self.grid = []
        self.initialise_grid()

    def initialise_grid(self):
        self.grid = [[set() for _ in range(self.max_y + 1)] for _ in range(self.max_x + 1)]

    def move_right(self, pos):
        right_rotation_output = {
            "N": "E", 
            "E": "S",
            "S": "W",
            "W": "N"
        }
        return (pos[0], pos[1], right_rotation_output[pos[2]])
        
    def move_left(self, pos):
        left_rotation_output = {
            "N": "W",
            "W": "S",
            "S": "E",
            "E": "N"
        }
        return (pos[0], pos[1], left_rotation_output[pos[2]])

    def move_forward(self, pos):
        if self.check_if_pos_has_scent(pos):
            return pos, False

        temp_pos = list(pos) 

        direction = temp_pos[2]

        if direction == "N":
            temp_pos[1] += 1
        elif direction == "S":
            temp_pos[1] -= 1
        elif direction == "E":
            temp_pos[0] += 1
        elif direction == "W":
            temp_pos[0] -= 1

        if self.check_if_pos_off_grid(temp_pos):
            self.mark_pos_with_scent(pos)
            return pos, True

        return tuple(temp_pos), False

    def check_if_pos_off_grid(self, pos):
        if pos[0] > self.max_x or pos[0] < self.min_x:
            return True
        
        if pos[1] > self.max_y or pos[1] < self.min_y:
            return True
        
        return False

    def check_if_pos_has_scent(self, pos):
        x, y, direction = pos[0], pos[1], pos[2]
        if 0 <= x <= self.max_x and 0 <= y <= self.max_y:
            return direction in self.grid[x][y]
        return False

    def mark_pos_with_scent(self, pos):
        x, y, direction = pos[0], pos[1], pos[2]
        if 0 <= x <= self.max_x and 0 <= y <= self.max_y:
            self.grid[x][y].add(direction)

def read_input_file(filename):
    with open(filename, 'r') as file:
        lines = [line.strip() for line in file if line.strip()]

    x, y = map(int, lines[0].split())
    grid_size = (x, y)

    robots = []
    for i in range(1, len(lines), 2):
        pos_line = lines[i]
        cmd_line = lines[i + 1]

        x_pos, y_pos, orientation = pos_line.split()
        robots.append({
            "start": (int(x_pos), int(y_pos), orientation),
            "commands": list(cmd_line)
        })

    return grid_size, robots


if __name__ == "__main__":
    grid_size, robots = read_input_file("../sample_input.txt")
    mars_planet = MarsPlanet(grid_size)
    print("Grid Size:", grid_size)
    
    for r in robots:
        isLost = False 
        
        for command in r["commands"]:
            if command == 'R':
                r["start"] = mars_planet.move_right(r["start"])
            
            elif command == 'F':
                r["start"], isLost = mars_planet.move_forward(r["start"])
            
            elif command == 'L':
                r["start"] = mars_planet.move_left(r["start"])
            
            if isLost:
                break
        
        print(f"{r['start'][0]} {r['start'][1]} {r['start'][2]} {'LOST' if isLost else ''}".strip())








        







