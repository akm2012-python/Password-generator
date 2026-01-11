import random

hard = "~`{}€£¥$♧◇♡♤■□●○•☆▪︎¤《》¡¿°.+×÷=/_<>[])(*&^%₹@-:;,?!._*1234567890abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
medium = "1234567890abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ@#!"
easy = "1234567890abcdefghijklmnopqrstuvwxyz"
ultra_easy = "1234567890"
ultra_hard = "+×÷=/_<>[])(*&^%₹#@-:;,?!.`~\|{}€£¥$♧◇♡♤■□●○•☆▪︎¤《》¡¿°"

while True:

    le = input(
        "SELECT PASSWORD TYPE (HARD, EASY, MEDIUM, ULTRA HARD, ULTRA EASY): "
    ).upper()

    while True:
        a = int(input("ENTER PASSWORD LENGTH (minimum 8): "))
        if a >= 8:
            break
        print("8 IS THE MINIMUM LENGTH FOR SECURITY")

    password = ""

    if le == "HARD":
        chars = hard
    elif le == "MEDIUM":
        chars = medium
    elif le == "EASY":
        chars = easy
    elif le == "ULTRA HARD":
        chars = ultra_hard
    elif le == "ULTRA EASY":
        chars = ultra_easy
    else:
        print("INVALID OPTION")
        exit()

    for i in range(a):
        password += random.choice(chars)

    print("GENERATED PASSWORD IS:", password)
    print('''


    ''')
