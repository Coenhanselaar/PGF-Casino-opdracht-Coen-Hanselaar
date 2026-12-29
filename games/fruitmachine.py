import random

from games.helpers import ask_for_bet
from rich.console import Console
from rich.panel import Panel

console = Console()

#Constanten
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
            console.print('[red]U heeft geen saldo meer. Het spel wordt beëindigd.[/red]')
            return balance
        intro_text = f'\nHuidige Saldo: €{balance:.2f}\n'
        console.print(
            Panel.fit(intro_text, title="Casino de Gouden Driehoek - Fruitmachine")
        )

        continue_playing = input('Druk op Enter om te spelen of typ "stop" om terug te gaan: ').strip().lower()
        if continue_playing == 'stop':
            return balance
        elif continue_playing != '':
            console.print('[red]Ongeldige invoer. Druk op Enter of typ "stop".[/red]')
            continue
        bet_amount = ask_for_bet(balance)
        balance = balance - bet_amount
        roll_1, roll_2, roll_3 = determine_rolls()
        result_text = f'{roll_1} | {roll_2} | {roll_3}'
        console.print(
            Panel.fit(result_text, title="Fruitmachine")
        )
        payout = determine_payout(roll_1, roll_2, roll_3,bet_amount)
        balance += payout
        if payout > bet_amount:
            balance_color = 'green'
            console.print('[green]U heeft gewonnen![/green]\n')
        elif payout == bet_amount:
            balance_color = 'yellow'
            console.print('[yellow]Twee gelijk. Inzet terug[/yellow]\n')
        else:
            balance_color = 'red'
            console.print('[red]U heeft verloren...[/red]\n')

        console.print(f'Uw nieuwe balans is: [{balance_color}]€{balance:.2f}[/{balance_color}]\n')








