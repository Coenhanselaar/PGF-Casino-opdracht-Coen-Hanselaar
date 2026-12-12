from profiles import initialize_player, get_current_balance, \
    update_current_balance, register_played_games, show_all_players, switch_account, remove_account, create_account, show_account
from games.roulette import play_roulette
from games.fruitmachine import play_fruitmachine
from games.blackjack import play_blackjack

#Constanten

ENTRANCE_FEE = 15.0
CONSUMPTION_COST = 2.5
COST_PER_GAME = 5.0
DIVIDER = '-'


def show_cost_overview(full_name, date_of_birth, buy_in_costs, number_of_games):
    print(
        '\n'
        'Uw persoonlijk kostenoverzicht\n'
        f'{DIVIDER * 30}\n'
        '\n'
        f'{full_name}\n'
        f'{date_of_birth}\n'
        '\n'
        f'Entree: €{ENTRANCE_FEE:.2f}\n'
        f'Verplichte consumptie: €{CONSUMPTION_COST:.2f}\n'
        f'Buy-in kosten: €{buy_in_costs:.2f} - {number_of_games} spellen\n'

    )


def show_main_menu():
    print(
        '\n'
        'Casino de Gouden Driehoek - hoofdmenu\n'
        f'{DIVIDER * 37}\n'
        '\n'
        'Maak uw keuze: \n'
        '1 - Spellen\n'
        '2 - Saldo\n'
        '3 - Account\n'
        '0 - Stop\n'
    )


def show_games_menu():
    print(
        '\n'
        'Casino de Gouden Driehoek - Spellen'
        '\n'
        f'{DIVIDER * 35}\n'
        '\n'
        'Maak uw keuze: \n'
        '1 - Fruitmachine\n'
        '2 - Roulette\n'
        '3 - Blackjack\n'
        '0 - Terug\n'

    )


def show_account_menu():
    print(
        'Casino de Gouden Driehoek - Account\n'
        f'{DIVIDER * 35}\n'
        '\n'
        'Maak uw keuze:\n'
        '1 - Toon alle accounts\n'
        '2 - Nieuw account\n'
        '3 - Wissel account\n'
        '4 - Verwijder account\n'
        '0 - Terug\n'
    )


def show_balance(balance):
    print(f'Uw huidige saldo is: €{balance:.2f}')


def main():
    print("\nWelkom bij Casino de Gouden Driehoek")
    print(f'{DIVIDER * 36}\n')

# dit gedeelte heb ik voor nu buiten het profiel gelaten.
# Het aantal gespeelde spellen moet uiteindelijk meegenomen worden in het profiel
# daarnaast wil ik een optie hebben om spellen bij te kopen

    while True:
        try:
            number_of_games = int(input('Hoe veel spellen gaat u spelen (€5,- per spel, max. 5 spellen): ').strip())
            if number_of_games < 1 or number_of_games > 5:
                raise ValueError
        except ValueError:
            print('Ongeldige invoer. Probeer opnieuw')
            continue
        break
    games_played = 0
    buy_in_costs = COST_PER_GAME * number_of_games
    total_fixed_costs = ENTRANCE_FEE + CONSUMPTION_COST + buy_in_costs

    initialize_player(total_fixed_costs)

    remaining_balance = get_current_balance()

#voorlopig uit gecommentarieerd: dit gedeelte moet terugkomen in het profiel overzicht
    # while True:
    #     overview_costs = input('Wilt u nog een apart kostenoverzicht (Y/N)?').strip().upper()
    #     if overview_costs in ('Y','N'):
    #         break
    # if overview_costs == 'Y':
    #     show_cost_overview(full_name, date_of_birth, buy_in_costs, number_of_games)
    #
    # if remaining_balance <= 0:
    #     exit(1)


    while True:
        if remaining_balance <= 0:
            print("U heeft geen saldo meer.")
            break
        show_main_menu()
        try:
            choice = int(input('Uw keuze: ').strip())
        except ValueError:
            print('Ongeldige invoer. Probeer opnieuw')
            continue

        match choice:
            case 1:
                while True:
                    if remaining_balance <= 0:
                        break
                    if games_played >= number_of_games:
                        print('\nU heeft al uw gekochte speelsessies gebruikt')
                        break
                    print(f'\nResterende speelsessies: {number_of_games - games_played}\n')
                    show_games_menu()
                    try:
                        game_choice = int(input('Uw keuze: ').strip())
                    except ValueError:
                        print('Ongeldige invoer. Probeer opnieuw')
                        continue
                    match game_choice:
                        case 1:
                            games_played += 1
                            remaining_balance = play_fruitmachine(remaining_balance)
                            update_current_balance(remaining_balance)
                            register_played_games("fruitmachine")
                        case 2:
                            games_played += 1
                            remaining_balance = play_roulette(remaining_balance)
                            update_current_balance(remaining_balance)
                            register_played_games("roulette")
                        case 3:
                            games_played += 1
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
                show_balance(remaining_balance)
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
                            remove_account()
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