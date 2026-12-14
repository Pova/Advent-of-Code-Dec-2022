import curses
import time
from curses import wrapper



def main(stdscr):
    curses.init_pair(1,curses.COLOR_BLUE,curses.COLOR_YELLOW)
    curses.init_pair(2,curses.COLOR_GREEN,curses.COLOR_BLACK)
    curses.init_pair(3,curses.COLOR_RED,curses.COLOR_BLACK)
    BLUE_AND_YELLOW = curses.color_pair(1)
    GREEN_AND_BLACK = curses.color_pair(2)
    RED_AND_BLACK = curses.color_pair(3)

    for i in range(100):
        stdscr.erase()
        color = GREEN_AND_BLACK
        if sympy.isprime(i):
            color = RED_AND_BLACK
        stdscr.addstr(10,10,f"{i}",color)
        stdscr.refresh()
        time.sleep(0.5)
    stdscr.getch()

wrapper(main)


with open('input_day9.txt') as f_in:
    data = f_in.read()
lines = data.split('\n')[:-1]

test = [
'R 4',
'U 4',
'L 3',
'D 1',
'R 4',
'D 1',
'L 5',
'R 2'
]

lines = test

#lines

#get bounds for the path:

min_i = 0 #x
max_i = 0 #x
min_j = 0 #y
max_j = 0 #y

i,j = 0,0
for line in lines:
    move = line.split()
    if move[0] == 'R':
        i += int(move[1])
        if i > max_i:
            max_i = i
    elif move[0] == 'D':
        j -= int(move[1])
        if j < min_j:
            min_j = j
    elif move[0] == 'L':
        i -= int(move[1])
        if i < min_i:
            min_i = i
    else:
        #move[0] == 'U'
        j += int(move[1])
        if j > max_j:
            max_j = j

print(f'min_i = {min_i}, max_i = {max_i}, min_j = {min_j}, max_j = {max_j}')
