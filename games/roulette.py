import random

def show_roulette_options():
    choice = int(input(
        'Maak uw keuze: \n'
        '1 - rood\n'
        '2 - zwart\n'
        '3 - even\n'
        '4 - oneven\n'
        '0 - Stop met spelen\n'
    ).strip())
    return choice


def ask_for_bet(balance):
    while True:
        try:
            bet_amount = float(input("Hoe veel wilt u inzetten: €"))
        except ValueError:
            print('Ongeldige invoer. Voer een getal in')
            continue
        if bet_amount > balance:
            print('Onvoldoende saldo. Probeer opnieuw')
        elif bet_amount <= 0:
            print('Ongeldige invoer. Inzet moet groter zijn dan €0')
        else:
            return bet_amount

def determine_win(choice, color, odd_even):
    won = False

    if choice == 1 and color == 'rood':
        won = True
    elif choice == 2 and color == 'zwart':
        won = True
    elif choice == 3 and odd_even == 'even':
        won = True
    elif choice == 4 and odd_even == 'oneven':
        won = True
    return won


def play_roulette(balance):
    print(
        'Welkom bij de Roulette tafel\n'
    )
    #rondeteller is nu 'overbodig'
    round_number = 1

    while True:
        if balance <= 0:
            print("U heeft geen saldo meer. Het spel wordt beëindigd")
            break
        choice = show_roulette_options()

        match choice:
            case 0:
                print("Tot ziens!")
                break
            case 1:
                print("U kiest rood.")
            case 2:
                print("U kiest zwart.")
            case 3:
                print("U kiest even.")
            case 4:
                print("U Kiest oneven.")
            case _:
                print("ongeldige keuze")
                continue

        bet_amount = ask_for_bet(balance)

        spin = random.randint(0, 36)

        odd_even = 'geen' if spin == 0 else ('even' if spin % 2 == 0 else 'oneven')

        if spin == 0:
            color = 'groen'
        elif 1 <= spin <= 18:
            color = 'zwart' if odd_even == 'even' else 'rood'
        else:
            color = 'rood' if odd_even == 'even' else 'zwart'

        won = determine_win(choice, color, odd_even)
        profit = bet_amount * 2 if won else 0
        balance = balance - bet_amount + profit
        print(f"De bal valt op {color} ({spin})")

        round_number += 1
        print('Gefeliciteerd, u heeft gewonnen!' if won else 'Helaas, u heeft verloren.')
        print(f"Uw nieuwe saldo is: €{balance:.2f}")

    return balance
