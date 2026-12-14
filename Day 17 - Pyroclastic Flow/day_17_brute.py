with open('input_day17.txt') as f_in:
    data = f_in.read()
lines = data.split('\n')[:-1]


rock1 = [
    ['.','.','@','@','@','@','.']
]
rock2 = [
    ['.','.','.','@','.','.','.'],
    ['.','.','@','@','@','.','.'],
    ['.','.','.','@','.','.','.']
]
rock3 = [
    ['.','.','.','.','@','.','.'],
    ['.','.','.','.','@','.','.'],
    ['.','.','@','@','@','.','.']
]
rock4 = [
    ['.','.','@','.','.','.','.'],
    ['.','.','@','.','.','.','.'],
    ['.','.','@','.','.','.','.'],
    ['.','.','@','.','.','.','.']
]
rock5 = [
    ['.','.','@','@','.','.','.'],
    ['.','.','@','@','.','.','.']
]
rocks = [rock1,rock2,rock3,rock4,rock5]

# initialize tower with just the floor
tower = {(i,0):'_' for i in range(7)}

def print_tower(tower):
    tower_str = ''
    tower_height = max(tower.keys(), key=lambda x:x[1])
    for height_idx in range(tower_height[1],-1,-1):
        line_str = ''
        for x_idx in range(7):
            line_str += tower[(x_idx,height_idx)]
        tower_str += '|' + line_str + '|\n'
    print(tower_str)


def applyMove(move,rock_positions):

    if move == '>':
        # right move
        # check if valid
        new_rock_positions = []
        for pos in rock_positions:
            new_pos = (pos[0]+1,pos[1])
            if new_pos[0]<7 and tower[new_pos] != '#':
                new_rock_positions.append(new_pos)
            else:
                # hit wall or rock formation!
                return rock_positions
        else:
            # reached end of for loop without issue
            # move pieces
            for pos in rock_positions:
                tower[pos] = '.'
            for new_pos in new_rock_positions:
                tower[new_pos] = '@'
            return new_rock_positions

    elif move == '<':
        # left move
        # check if valid
        new_rock_positions = []
        for pos in rock_positions:
            new_pos = (pos[0]-1,pos[1])
            if new_pos[0]>=0 and tower[new_pos] != '#':
                new_rock_positions.append(new_pos)
            else:
                # hit wall or rock formation!
                return rock_positions
        else:
            # reached end of for loop without issue
            # move pieces
            for pos in rock_positions:
                tower[pos] = '.'
            for new_pos in new_rock_positions:
                tower[new_pos] = '@'
            return new_rock_positions
    else:
        print('invalid move')

"""
Spawn Rock (append to tower)
Move left/right
Move down
"""
move_count = len(lines[0])
rock_idx = 0
move_idx = 0
top_idx = 0

while rock_idx<1000000000000:
    # Create 3 rows of distance

    for row_num in range(top_idx+1,top_idx+4):
        if (0,row_num) in tower.keys():
            continue
        else:
            for i in range(7):
                tower[(i,row_num)] = '.'

    # Spawn rock
    mod_rock_idx = rock_idx%5
    rock_to_add = rocks[mod_rock_idx]
    rock_positions = []

    for j in range(len(rock_to_add)):
        rock_row = rock_to_add[-1-j]
        for i in range(7):
            tower[(i,top_idx+4+j)] = rock_row[i]
            if rock_row[i] == '@':
                rock_positions.append((i,top_idx+4+j))

    position_finalized = False

    while not position_finalized:

        # Apply horizontal move

        rock_positions = applyMove(lines[0][move_idx], rock_positions)

        if move_idx<move_count-1:
            move_idx += 1
        else:
            move_idx = 0

        # Apply vertical move

        for pos in rock_positions:
            if tower[(pos[0],pos[1]-1)] == '@':
                continue
            elif tower[(pos[0],pos[1]-1)] == '.':
                continue
            else:
                # falling rock hit something!
                # finalize positions here (no need to update rock positions)
                position_finalized = True
                for pos in rock_positions:
                    tower[pos] = '#'
                    if pos[1]>top_idx:
                        top_idx = pos[1]
                break
        else:
            new_rock_positions = []
            for pos in rock_positions:
                new_rock_positions.append((pos[0],pos[1]-1))
                for pos in rock_positions:
                    tower[pos] = '.'
                for new_pos in new_rock_positions:
                    tower[new_pos] = '@'
            rock_positions = new_rock_positions

    rock_idx += 1

print(f'After 1000000000000 rocks... Height = {top_idx}')
