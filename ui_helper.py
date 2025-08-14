import os
import platform

def flush():
    if platform.system() == "Windows":
        os.system("cls")
    else:
        os.system("clear")