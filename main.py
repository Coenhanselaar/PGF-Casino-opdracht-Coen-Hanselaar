from datetime import date
from games.roulette import play_roulette
from games.fruitmachine import play_fruitmachine
from games.blackjack import play_blackjack

#Constanten

ENTRANCE_FEE = 15.0
CONSUMPTION_COST = 2.5
COST_PER_GAME = 5.0
MIN_AGE = 18
DIVIDER = '-'

def check_age(date_of_birth):
    today = date.today()
    try:
        birth_day, birth_month, birth_year = date_of_birth.split("-")
        birth_day = int(birth_day)
        birth_month = int(birth_month)
        birth_year = int(birth_year)
        date_check = date(birth_year, birth_month, birth_day)
        if date_check > today:
            raise ValueError
    except ValueError:
        print('Voer een geldige geboortedatum in.')
        return None
    age = today.year - birth_year
    if birth_month > today.month:
        age -= 1
    elif birth_month == today.month:
        if birth_day > today.day:
            age -= 1
    if age < MIN_AGE:
        print(f'Toegang geweigerd. U bent onder de 18.')
        exit(1)
    return date_of_birth, age


def determine_salutation(full_name, gender):
    if gender == 'M':
        salutation = 'meneer '
    elif gender == 'V':
        salutation = 'mevrouw '
    else:
        salutation = ''
    return f'{salutation}{full_name}'


def show_welcome_message(starting_budget, total_fixed_costs, remaining_balance, salutation):
    if remaining_balance > 0:
        greeting = "Welkom, "
        message = "Veel plezier!"
    else:
        greeting = "Beste, "
        message = "Uw toegang is geweigerd"
    print(
        '\n'
        'Casino de Gouden Driehoek\n'
        f'{DIVIDER * 25}\n'
        '\n'
        f"{greeting}{salutation}\n"
        f'\n'
        f'Startbudget: €{starting_budget:.2f}\n'
        f'Vaste kosten: €{total_fixed_costs:.2f}\n'
        f'Saldo: €{remaining_balance:.2f}\n'
        '\n'
        f'{message}'
        '\n'
    )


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


def show_balance(balance):
    print(f'Uw huidige saldo is: €{balance:.2f}')


def show_account (salutation, date_of_birth, age):
    print(
        f'{salutation}\n'
        f'Geboortedatum: {date_of_birth}\n'
        f'Leeftijd: {age}\n'
    )


def main():
    print("\nWelkom bij Casino de Gouden Driehoek")
    print(f'{DIVIDER * 36}\n')

    #persoonlijke informatie

    first_name =input('Voer hier uw voornaam in: ').strip().capitalize()
    last_name = input('Voer hier uw achternaam in: ').strip().capitalize()
    full_name = f'{first_name} {last_name}'

    while True:
        date_of_birth = input('Voer hier uw geboortedatum in (dd-mm-yyyy): ').strip()
        result = check_age(date_of_birth)
        if result is not None:
            date_of_birth, age = result
            break

    gender = input('Voer hier uw geslacht in M/V/X: ').strip().upper()
    salutation = determine_salutation(full_name, gender)

    #financiële informatie

    while True:
        try:
            starting_budget = float(input('Wat is uw startbudget: €').strip())
            if starting_budget <= 0:
                raise ValueError
        except ValueError:
            print('Ongeldige invoer. Probeer opnieuw')
            continue
        break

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
    remaining_balance = starting_budget - total_fixed_costs
    show_welcome_message(starting_budget,total_fixed_costs, remaining_balance, salutation)
    while True:
        overview_costs = input('Wilt u nog een apart kostenoverzicht (Y/N)?').strip().upper()
        if overview_costs in ('Y','N'):
            break
    if overview_costs == 'Y':
        show_cost_overview(full_name, date_of_birth, buy_in_costs, number_of_games)

    if remaining_balance <= 0:
        exit(1)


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
                        case 2:
                            games_played += 1
                            remaining_balance = play_roulette(remaining_balance)
                        case 3:
                            games_played += 1
                            remaining_balance = play_blackjack(remaining_balance)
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
                print()
                show_account(salutation, date_of_birth, age)
            case 0:
                print('\nTot ziens!\n')
                break
            case _:
                print("Ongeldige keuze. Probeer opnieuw.")
                continue

    print(f"Uw definitieve eindsaldo is: €{remaining_balance:.2f}")
main()