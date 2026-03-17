#human benchmark clicker

import pyautogui
import time


input ("Press Enter to start watching...")

pyautogui.FAILSAFE = True
# waits for the pixel at 601,545 to turn to green rgb (75, 219, 106), then clicks
while True:
    print("Waiting...")
    if pyautogui.pixel(601,545) == (75, 219, 106):
        pyautogui.click()
        time.sleep(0.01)
        print("Clicked!")
        break