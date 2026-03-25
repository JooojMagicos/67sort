# This is a sample Python script.
import time
from asyncio import wait

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

import matplotlib.pyplot as plt


def sixsevensort(arr):
    arr = [x for x in arr if x == 6 or x == 7]
    if arr[0] > arr[1]:
        arr[0], arr[1] = arr[1], arr[0]
    for i in range(6):
        plt.bar([5,6],arr)
        plt.show()
        arr.reverse()
        time.sleep(0.4)
    print(arr)


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    sixsevensort([1, 2, 3, 4, 5, 6,7,8,9])

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
