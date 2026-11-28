from microbit import *
import robotbit
import music

# =====================================
# POSIÇÃO INICIAL
# =====================================

robotbit.servo(robotbit.Servos.S6, 90)  # Ombro
robotbit.servo(robotbit.Servos.S7, 90)  # Cotovelo
robotbit.servo(robotbit.Servos.S8, 90)  # Garra/Mão

display.show(Image.HEART)

# Som de inicialização
music.pitch(523, 120)
music.pitch(659, 120)
music.pitch(784, 220)

sleep(1000)

# =====================================
# SONS
# =====================================

def som_brilho():
    music.pitch(784, 100)
    music.pitch(988, 100)
    music.pitch(1175, 250)

def som_gargalhada():
    music.pitch(900, 100)
    music.pitch(700, 100)
    music.pitch(1100, 100)
    music.pitch(600, 200)

# =====================================
# MOVIMENTOS
# =====================================

def BracoEstica():
    display.show("1")

    for angulo in range(90, 171, 3):
        robotbit.servo(robotbit.Servos.S7, angulo)
        sleep(20)

    sleep(500)

    for angulo in range(170, 89, -3):
        robotbit.servo(robotbit.Servos.S7, angulo)
        sleep(20)


def FrenteTras():
    display.show("2")

    for angulo in range(90, 131, 2):
        robotbit.servo(robotbit.Servos.S6, angulo)
        sleep(20)

    for angulo in range(130, 49, -2):
        robotbit.servo(robotbit.Servos.S6, angulo)
        sleep(20)

    for angulo in range(50, 91, 2):
        robotbit.servo(robotbit.Servos.S6, angulo)
        sleep(20)


def Chamar():
    display.show("3")

    for i in range(3):
        robotbit.servo(robotbit.Servos.S8, 40)
        sleep(300)

        robotbit.servo(robotbit.Servos.S8, 120)
        sleep(300)

    robotbit.servo(robotbit.Servos.S8, 90)


def Acenar():
    display.show("5")

    for i in range(3):
        robotbit.servo(robotbit.Servos.S6, 60)
        sleep(300)

        robotbit.servo(robotbit.Servos.S6, 120)
        sleep(300)

    robotbit.servo(robotbit.Servos.S6, 90)


def DobraCotovelo():
    display.show("0")

    robotbit.servo(robotbit.Servos.S7, 40)
    sleep(500)

    robotbit.servo(robotbit.Servos.S7, 140)
    sleep(500)

    robotbit.servo(robotbit.Servos.S7, 90)


def ArticularBraco():

    display.show("4")

    robotbit.servo(robotbit.Servos.S6, 60)
    sleep(400)

    robotbit.servo(robotbit.Servos.S7, 130)
    sleep(400)

    robotbit.servo(robotbit.Servos.S8, 40)
    sleep(400)

    robotbit.servo(robotbit.Servos.S8, 90)
    sleep(200)

    robotbit.servo(robotbit.Servos