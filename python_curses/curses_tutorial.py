import curses
import time
import sympy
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
