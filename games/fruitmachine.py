import random

from games.helpers import ask_for_bet


#Constanten
DIVIDER = "-"
SYMBOLS = ('kers', 'citroen', 'ster', 'hart', 'bel')


def determine_rolls():
    roll_1 = random.choice(SYMBOLS)
    roll_2 = random.choice(SYMBOLS)
    roll_3 = random.choice(SYMBOLS)
    return roll_1, roll_2, roll_3

def determine_payout(roll_1, roll_2, roll_3, bet_amount):
    if roll_1 == roll_2 and roll_1 == roll_3:
        payout = bet_amount * 3
    elif roll_1 == roll_2 or roll_1 == roll_3 or roll_2 == roll_3:
        payout = bet_amount
    else:
        payout = 0
    return payout


def play_fruitmachine(balance):

    while True:
        if balance <= 0:
            print('U heeft geen saldo meer. Het spel wordt beëindigd.')
            return balance
        print(
            'Casino de Gouden Driehoek - Fruitmachine\n'
            f'{DIVIDER*40}\n'
            f'\nHuidige Saldo: €{balance:.2f}\n'
        )
        continue_playing = input('Druk op Enter om te spelen of typ "stop" om terug te gaan: ').strip().lower()
        if continue_playing == 'stop':
            return balance
        elif continue_playing != '':
            print('Ongeldige invoer. Druk op Enter of typ "stop".')
            continue
        bet_amount = ask_for_bet(balance)
        balance = balance - bet_amount
        roll_1, roll_2, roll_3 = determine_rolls()
        print('\n')
        print(roll_1, roll_2, roll_3)
        print('\n')
        payout = determine_payout(roll_1, roll_2, roll_3,bet_amount)
        balance += payout
        if payout > bet_amount:
            print('U heeft gewonnen!')
        elif payout == bet_amount:
            print('Twee gelijk. Inzet terug\n')
        else:
            print('U heeft verloren...')
            '\n'
        print(f'Uw nieuwe balans is: €{balance:.2f}\n')








