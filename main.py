import random
import sys
import time
from pynput import keyboard

# Startvärdena väljer du själv.
spelare_hp = 100
fiende_hp = 100
enter = 0
val = 1
meny_val = 0

# Ditt första kort börjar här.

def slowPrint(string, speed=0.075):
    for char in string:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    time.sleep(0.2)

def clear():
    print("\033[H\033[J", end="")

char = [
    r"  `o^     ",
    r"^\/O\_+---",
    r"  /O\     ",
    r" _| /_    "
]

en = [
    r"     ^o´  ",
    r"---+_/0\/^",
    r"     /0\  ",
    r"    _\ |_ "
]

vinnst_sprite_spelare = [
    r"   `o^    ",
    r"  \/O\/   ",
    r"   /O\    ",
    r"  _\ /_   "
]

vinnst_sprite_fiende = [
    r"   ^o´    ",
    r"  \/O\/   ",
    r"   /O\    ",
    r"  _\ /_   "
]

attackera_sprite = [
    r"+----------+",
    r"|attackera?|",
    r"+----------+"
]

heala_sprite = [
    r"+----------+",
    r"|  heala?  |",
    r"+----------+"
]

start_sprite = [
    r"+----------+",
    r"|   start  |",
    r"+----------+"
]

tut_sprite = [
    r"+----------+",
    r"| tutorial |",
    r"+----------+"
]

dark = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40]
grey = [13, 14, 15, 16, 17, 18, 23, 24, 25, 26, 27, 28]

def prGreen(x):
    sys.stdout.write("\033[92m {}\033[00m".format(x))

def prRed(x): 
    sys.stdout.write("\033[91m {}\033[00m".format(x))

def on_press(key):
    global val, enter
    if key == keyboard.Key.right:
        if val == 1:
            val = 2
        else:
            val = 1
    if key == keyboard.Key.left:
        if val == 1:
            val = 2
        else:
            val = 1
    if key == keyboard.Key.enter:
        enter = 1
    
def on_release(key):
    global enter
    if key == keyboard.Key.enter:
        time.sleep(0.05)
        enter = 0

listener = keyboard.Listener(on_press=on_press, on_release=on_release)
listener.start()

#y10 = fiende vinnst
#y9 = spelare vinnst
#y8 = fiende grönt hp
#y7 = spelare grönt hp
#y6 = fiende heal?
#y5 = spelare heal
#y4 = spelare skada
#y3 = fiende skada
#y2 = fiende hugg
#y1 = spelare hugg
#y0 = normal

def render(x, ex, y):
    global spelare_hp, fiende_hp
    clear()
    if y != 7:
        if spelare_hp >= 25:
            sys.stdout.write(f"{spelare_namn}: {spelare_hp}")
        else:
            sys.stdout.write(f"{spelare_namn}:")
            prRed(spelare_hp)
    else:
        sys.stdout.write(f"{spelare_namn}:")
        prGreen(spelare_hp)
    for i in range(0, 20 - (len(spelare_namn) + len(str(spelare_hp)) + 2)):
        sys.stdout.write(" ")
    if y != 8:
        if fiende_hp >= 25:
            sys.stdout.write(f"fiende hp: {fiende_hp}")
        else:
            sys.stdout.write("fiende hp:")
            prRed(fiende_hp)
    else:
        sys.stdout.write("fiende hp:")
        prGreen(fiende_hp)
    sys.stdout.write("\n")
    for a in range(4):
        if y != 5:
            for b in range(x):
                sys.stdout.write(" ")
        else:
            for b in range(x - 1):
                sys.stdout.write(" ")

        if y == 1 and a == 1:
            sys.stdout.write(" ")
        if y != 4:
            if y == 5:
                prGreen(char[a])
            else:
                if y != 9:
                    if y != 10:
                        sys.stdout.write(char[a])
                    else:
                        prRed(char[a])
                else:
                    sys.stdout.write(vinnst_sprite_spelare[a])
        else:
            sys.stdout.write("          ")

        if y == 1 and a == 1 or y == 2 and a == 1:
            for b in range(ex + 19 - x):
                sys.stdout.write(" ")
        elif y == 6:
            for b in range(ex + 19 - x):
                sys.stdout.write(" ")
        else:
            for b in range(ex + 20 - x):
                sys.stdout.write(" ")
        if y != 3:
            if y != 6:
                if y != 10:
                    if y != 9:
                        sys.stdout.write(en[a])
                    else:
                        prRed(en[a])
                else:
                    sys.stdout.write(vinnst_sprite_fiende[a])
            else:
                prGreen(en[a])

        sys.stdout.write("\n")
    sys.stdout.flush()

def attack(speed):
    x = 1
    try:
        direktion = 1
        while True:
            clear()
            render(10, 0, 0)
            #print("\n")
            sys.stdout.write("     ")
            for i in range(1, 41):
                if x == i + 1:
                    sys.stdout.write("▐")
                elif x == i:
                    sys.stdout.write("▌")
                else:
                    if i in dark:
                        sys.stdout.write("░")
                    elif i in grey:
                        sys.stdout.write("▒")
                    else:
                        sys.stdout.write("▓")
            sys.stdout.flush()
            time.sleep(speed)
            if direktion == 1:
                x += 1
            else:
                x -= 1
            if x > 39:
                if direktion == 1:
                    direktion = 0
            elif x < 2:
                if direktion == 0:
                    direktion = 1
    except KeyboardInterrupt:
        pass
        
    if x in dark:
        return 0
    elif x in grey:
        return 1
    else:
        return 2

def anim(x, dmg):
    global fiende_hp, spelare_hp
    if x == 0:
        for i in range(1, 10):
            render(10 + i, 0, 0)
            time.sleep((1.2 ** i)/10)
        for i in range(1, 3):
            render(19, 0, 1)
            time.sleep(0.2)
            render(19, 0, 0)
            time.sleep(0.2)
        for i in range(1, 3):
            render(19, 0, 3)
            time.sleep(0.4)
            render(19, 0, 0)
            time.sleep(0.4)
        fiende_hp -= dmg
        for i in range(1, 10):
            render(19 -i, 0, 0)
            time.sleep(((5/6) ** i)/10)
    elif x == 1:
        for i in range(1, 10):
            render(10, 0-i, 0)
            time.sleep((1.2 ** i)/10)
        for i in range(1, 3):
            render(10, -9, 2)
            time.sleep(0.2)
            render(10, -9, 0)
            time.sleep(0.2)
        for i in range(1, 3):
            render(10, -9, 4)
            time.sleep(0.4)
            render(10, -9, 0)
            time.sleep(0.4)
        spelare_hp -= dmg
        for i in range(1, 10):
            render(10, -9+i, 0)
            time.sleep(((5/6) ** i)/10)
    elif x == 2:
        for i in range(1, 3):
            render(10, 0, 5)
            time.sleep(0.4)
            render(10, 0, 0)
            time.sleep(0.4)
    elif x == 3:
        for i in range(1, 3):
            render(10, 0, 6)
            time.sleep(0.4)
            render(10, 0, 0)
            time.sleep(0.4)
    elif x == 4:
        render(10, 0, 9)
    elif x == 5:
        render(10, 0, 10)

#x0 = spelare attackerar
#x1 = fiende attackerar
#x2 = spelare healar
#x3 = fiende healar
#x4 = vinnst spelare
#x5 = vinnst fiende

def combat_val(x):
    global bs, val
    if x == 1:
        time.sleep(0.2)
        clear()
        render(10, 0, 0)
        for a in range(3):
            for b in range(18):
                sys.stdout.write(" ")
            prGreen(attackera_sprite[a])
            sys.stdout.write("\n")
        sys.stdout.flush()
        while True:
            if enter == 1:
                bs = "attackera"
                break
    elif x == 2:
        time.sleep(0.2)
        while True:
            clear()
            render(10, 0, 0)
            for a in range(3):
                for b in range(8):
                    sys.stdout.write(" ")
                if val == 1:
                    prGreen(attackera_sprite[a])
                else:
                    sys.stdout.write(" ")
                    sys.stdout.write(attackera_sprite[a])
                if val != 2:
                    for b in range(10):
                        sys.stdout.write(" ")
                else:
                    for b in range(9):
                        sys.stdout.write(" ")
                if val == 2:
                    prGreen(heala_sprite[a])
                else:
                    sys.stdout.write(heala_sprite[a])
                sys.stdout.write("\n")

            if enter == 1:
                if val == 1:
                    bs = "attackera"
                else:
                    bs = "heala"
                break
            time.sleep(0.05)
        
#22

def vinnst():
    clear()
    anim(4, 0)
    slowPrint("DU VANN1!!1!!")
    quit()

def förlust():
    clear()
    anim(5, 0)
    slowPrint("Du förlorade </3")
    quit()

def tutorial():
    clear()
    slowPrint("Målet med spelet är att slå din motståndare. ")
    slowPrint("Ni kommer att turas om med att antingen attackera eller heala. ")
    time.sleep(0.5)
    sys.stdout.write("\n")
    slowPrint("När du attackerar så kommer du behöva träffa av mitten av en linje:")
    print("░░░░░░░░░░░░▒▒▒▒▒▒▓▓▐▌▓▒▒▒▒▒░░░░░░░░░░░░\n ")
    slowPrint("Målet är att trycka control + c när pekaren (▐▌) är i mitten av rektangeln. ")
    time.sleep(0.5)
    clear()
    slowPrint("Om du väljer att heala så kommer du få 10 hp. ")
    time.sleep(1)

def menu():
    while True:
        clear()
        for a in range(3):
            for b in range(8):
                sys.stdout.write(" ")
            if val == 1:
                prGreen(start_sprite[a])
            else:
                sys.stdout.write(" ")
                sys.stdout.write(start_sprite[a])
            if val != 2:
                for b in range(10):
                    sys.stdout.write(" ")
            else:
                for b in range(9):
                    sys.stdout.write(" ")
            if val == 2:
                prGreen(tut_sprite[a])
            else:
                sys.stdout.write(tut_sprite[a])
            sys.stdout.write("\n")
        
        if enter == 1:
            if val == 1:
                return 1
            else:
                return 2
        time.sleep(0.05)

spelare_namn = input("Vad är ditt namn?: ")

time.sleep(0.5)

while True:
    meny_val = menu()
    time.sleep(0.5)
    if meny_val == 1:
        break
    else:
        tutorial()

while True:
    render(10, 0, 0)
    if spelare_hp <= 90:
        combat_val(2)
    else:
        combat_val(1)
    if bs == "heala":
        if spelare_hp - 10 > 100:
            spelare_hp = 100
        else:
            spelare_hp = spelare_hp + 10
        anim(2, 0)
        render(10, 0, 7)
        slowPrint("Du fick 10 hp. ")
        time.sleep(1)
    elif bs == "attackera":
        damage = attack(0.02)
        if damage == 2:
            anim(0, 10)
            slowPrint("Du gjorde 10 skada. ")
        elif damage == 1:
            anim(0, 5)
            slowPrint("Du gjorde 5 skada. ")
        else:
            render(10, 0, 0)
            slowPrint("Du gjorde 0 skada. ")

        if fiende_hp <= 0:
            fiende_hp = 0
            time.sleep(1)
            vinnst()
        time.sleep(1)
    
    clear()
    render(10, 0, 0)
    slowPrint("Motståndarens tur. ")
    time.sleep(0.5)
    if fiende_hp <= 90:
        damage = random.randint(1, 4)
    else:
        damage = random.randint(1, 3)

    if damage == 4:
        anim(3, 0)
        fiende_hp = fiende_hp + 10
        render(10, 0, 8)
        slowPrint("Motståndaren fick 10 hp.")
    elif damage == 2:
        anim(1, 10)
        slowPrint("Motståndaren gjorde 10 skada. ")
    elif damage == 1:
        anim(1, 5)
        slowPrint("Motståndaren gjorde 5 skada. ")
    else:
        slowPrint("Motståndaren gjorde 0 skada. ")
    if spelare_hp <= 0:
        spelare_hp = 0
        time.sleep(1)
        förlust()
    time.sleep(1)
    clear()
    render(10, 0, 0)