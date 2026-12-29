import random
from games.helpers import ask_for_bet
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()

def show_roulette_options():
    table = Table(expand=True)
    table.add_column("Optie")
    table.add_column("Inzet op")
    table.add_row("1", "Rood")
    table.add_row("2", "Zwart")
    table.add_row("3", "Even")
    table.add_row("4", "Oneven")
    table.add_row("0", "Stop met spelen")
    console.print(
        Panel.fit(table, title="Casino de Gouden Driehoek - Roulette")
    )
    choice = int(input('Maak uw keuze: ').strip())
    return choice


def determine_win(choice: int, color, odd_even):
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
    console.print(
        Panel.fit(
            "\nWelkom aan de roulettetafel!\n",
            title="Casino de Gouden Driehoek - Roulette"
        )
    )

    while True:
        if balance <= 0:
            console.print("[red]U heeft geen saldo meer. Het spel wordt beëindigd[/red]")
            break
        try:
            choice = show_roulette_options()
        except ValueError:
            console.print('[red]Ongeldige keuze. Probeer opnieuw[/red]')
            continue
        match choice:
            case 0:
                console.print("[b]Tot ziens![/b]")
                break
            case 1:
                console.print("U kiest [red]rood[/red].")
            case 2:
                console.print("U kiest [bright_white]zwart[/bright_white].")
            case 3:
                console.print("U kiest [u]even[/u].")
            case 4:
                console.print("U kiest [u]oneven[/u].")
            case _:
                console.print("[red]Ongeldige keuze. Probeer opnieuw[/red]")
                continue
            # Bright white gekozen voor zwart vanwege zwarte achtergrond console

        bet_amount = ask_for_bet(balance)

        spin = random.randint(0, 36)

        odd_even = 'geen' if spin == 0 else ('even' if spin % 2 == 0 else 'oneven')

        if spin == 0:
            color = 'groen'
        elif 1 <= spin <= 18:
            color = 'zwart' if odd_even == 'even' else 'rood'
        else:
            color = 'rood' if odd_even == 'even' else 'zwart'

        if color == 'rood':
            rich_color = 'red'
        elif color == 'zwart':
            rich_color = 'bright_white'
        else:
            rich_color = 'green'

        won = determine_win(choice, color, odd_even)
        profit = bet_amount * 2 if won else 0
        balance = balance - bet_amount + profit
        if won:
            balance_color = "green"
            result_message = '[green]Gefeliciteerd, u heeft gewonnen![/green]'
        else:
            balance_color = "red"
            result_message = '[red]Helaas, u heeft verloren.[/red]'

        saldo_message = (f"\nUw nieuwe saldo is: [{balance_color}]€{balance:.2f}[/{balance_color}]\n")

        result_text = (f"\nDe bal valt op [{rich_color}]{color}[/{rich_color}] ([u]{spin}[/u])")
        console.print(
            Panel.fit(f'{result_text}\n{result_message}\n{saldo_message}', title="Casino de Gouden Driehoek - Roulette resultaat")
        )


    return balance
