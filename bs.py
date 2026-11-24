for i in range(1, 11):
    print((0.6 ** i)/1)

def attack(speed):
    x = 1
    try:
        direktion = 1
        while True:
            clear()
            printGraphic()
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