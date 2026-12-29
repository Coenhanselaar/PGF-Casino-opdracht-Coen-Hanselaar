from profiles import initialize_player, get_current_balance, \
    update_current_balance, register_played_games, show_all_players, switch_account, remove_account, create_account, show_account
from games.roulette import play_roulette
from games.fruitmachine import play_fruitmachine
from games.blackjack import play_blackjack
from config import ENTRANCE_FEE, CONSUMPTION_COST, COST_PER_GAME, DIVIDER
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()


def show_main_menu():
    table = Table(expand=True)
    table.add_column("Optie")
    table.add_column("Actie")
    table.add_row("1", "Spellen")
    table.add_row("2", "Saldo")
    table.add_row("3", "Account")
    table.add_row("0", "Stop")
    console.print(
        Panel.fit(table, title="Casino de Gouden Driehoek - Hoofdmenu")
    )

def show_games_menu():
    table = Table(expand=True)
    table.add_column("Optie")
    table.add_column("Spel")
    table.add_row("1", "Fruitmachine")
    table.add_row("2", "Roulette")
    table.add_row("3", "Blackjack")
    table.add_row("0", "Terug")
    console.print(
        Panel.fit(table, title="Casino de Gouden Driehoek - Spellen")
    )

def show_account_menu():
    table = Table(expand=True)
    table.add_column("Optie")
    table.add_column("Actie")
    table.add_row("1", "Toon alle accounts")
    table.add_row("2", "Nieuw account")
    table.add_row("3", "Wissel account")
    table.add_row("4", "Verwijder account")
    table.add_row("0", "Terug")
    console.print(
        Panel.fit(table, title="Casino de Gouden Driehoek - Account")
    )


def show_balance(balance):
    print(f'Uw huidige saldo is: €{balance:.2f}')


def main():
    print("\nWelkom bij Casino de Gouden Driehoek")
    print(f'{DIVIDER * 36}\n')


    total_fixed_costs = ENTRANCE_FEE + CONSUMPTION_COST

    initialize_player(total_fixed_costs)

    remaining_balance = get_current_balance()

    while True:

        show_main_menu()
        try:
            choice = int(input('Uw keuze: ').strip())
        except ValueError:
            print('Ongeldige invoer. Probeer opnieuw')
            continue

        match choice:
            case 1:
                while True:
                    if remaining_balance <= COST_PER_GAME:
                        print('U heeft onvoldoende saldo om te spelen.')
                        break

                    show_games_menu()
                    try:
                        game_choice = int(input('Uw keuze: ').strip())
                    except ValueError:
                        print('Ongeldige invoer. Probeer opnieuw')
                        continue
                    match game_choice:
                        case 1:
                            remaining_balance -= COST_PER_GAME
                            update_current_balance(remaining_balance)
                            remaining_balance = play_fruitmachine(remaining_balance)
                            update_current_balance(remaining_balance)
                            register_played_games("fruitmachine")
                        case 2:
                            remaining_balance -= COST_PER_GAME
                            update_current_balance(remaining_balance)
                            remaining_balance = play_roulette(remaining_balance)
                            update_current_balance(remaining_balance)
                            register_played_games("roulette")
                        case 3:
                            remaining_balance -= COST_PER_GAME
                            update_current_balance(remaining_balance)
                            remaining_balance = play_blackjack(remaining_balance)
                            update_current_balance(remaining_balance)
                            register_played_games("blackjack")
                        case 0:
                            break
                        case _:
                            print('Ongeldige keuze. Probeer opnieuw.')
                            continue
            case 2:
                print()
                show_balance(get_current_balance())
                continue
            case 3:
                show_account()
                while True:
                    show_account_menu()
                    try:
                        account_menu_choice = int(input('Uw keuze: ').strip())
                    except ValueError:
                        print('Ongeldige invoer. Probeer opnieuw')
                        continue
                    match account_menu_choice:
                        case 1:
                            show_all_players()
                        case 2:
                            create_account(total_fixed_costs)
                            remaining_balance = get_current_balance()
                        case 3:
                            switch_account()
                            remaining_balance = get_current_balance()
                        case 4:
                            account_removed = remove_account()
                            if account_removed:
                                initialize_player(total_fixed_costs)
                                remaining_balance = get_current_balance()
                                break
                            remaining_balance = get_current_balance()
                        case 0:
                            break
                        case _:
                            print('Ongeldige keuze. Probeer opnieuw.')
                            continue

            case 0:
                print('\nTot ziens!\n')
                break
            case _:
                print("Ongeldige keuze. Probeer opnieuw.")
                continue

    print(f"Uw definitieve eindsaldo is: €{remaining_balance:.2f}")
main()