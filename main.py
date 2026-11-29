from datetime import date
from games.roulette import play_roulette
from games.fruitmachine import play_fruitmachine

#Constanten

ENTRANCE_FEE = 15.0
CONSUMPTION_COST = 2.5
COST_PER_GAME = 5.0
MIN_AGE = 18
DIVIDER = '-'

# Testwaardes

# first_name ='John'
# last_name = 'Doe'
# date_of_birth = '10-10-2001'
# gender = 'M'
def check_age(date_of_birth):
    today = date.today()
    birth_day, birth_month, birth_year = date_of_birth.split("-")
    birth_day = int(birth_day)
    birth_month = int(birth_month)
    birth_year = int(birth_year)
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

def show_welcome_message(starting_budget,total_fixed_costs,remaining_balance, salutation):
    if remaining_balance > 0:
        greeting = "Welkom, "
        message = "Veel plezier!"
    else:
        greeting = "Beste, "
        message = "Uw toegang is geweigerd"
    print(
        '\n'
        'Casino de Gouden Driehoek\n'
        '\n'
        f'{DIVIDER*25}\n'

        f"{greeting}{salutation}"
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
        '\n'
        f'{DIVIDER*30}\n'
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
        '\n'
        f'{DIVIDER*30}\n'
       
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
        f'{DIVIDER*35}\n'

        'Maak uw keuze: \n'
        '1 - Fruitmachine\n'
        '2 - Roulette\n'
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
    print("Welkom bij Casino de Gouden Driehoek\n")
    print(DIVIDER*35)
    first_name =input('voer hier uw voornaam in: ').strip().capitalize()
    last_name = input('voer hier uw achternaam in: ').strip().capitalize()
    full_name = f'{first_name} {last_name}'
    date_of_birth = input('Voer hier uw geboortedatum in (dd-mm-yyyy): ').strip()
    #todo vaildatie van geboortedatum toevoegen. Er zijn nu nog onmogelijke datums mogelijk.
    date_of_birth, age = check_age(date_of_birth)
    gender = input('Voer hier uw geslacht in M/V/X: ').strip().upper()
    salutation = determine_salutation(full_name, gender)
    starting_budget = float(input('Wat is uw startbudget: €').strip())
    number_of_games = int(input('Hoe veel spellen gaat u spelen (€5,- per spel): ').strip())
    #todo negatieve waarde invoer is mogelijk, waardoor je meer budget krijgt.
    #todo hoe kan ik hier de invoer valideren?
    buy_in_costs = COST_PER_GAME * number_of_games
    total_fixed_costs = ENTRANCE_FEE + CONSUMPTION_COST + buy_in_costs
    remaining_balance = starting_budget - total_fixed_costs
    show_welcome_message(starting_budget,total_fixed_costs, remaining_balance, salutation)
    overview_costs = input('Wilt u nog een apart kostenoverzicht (Y/N)?').strip().upper()
    if overview_costs == 'Y':
        show_cost_overview(full_name, date_of_birth, buy_in_costs, number_of_games)

    if remaining_balance <= 0:
        exit(1)

    #todo: Maximaal 5 spellen toestaan.
    while True:
        if remaining_balance <= 0:
            print("U heeft geen saldo meer.")
            break
        show_main_menu()
        choice = int(input('Maak uw keuze: ').strip())
        match choice:
            case 1:
                while True:
                    if remaining_balance <= 0:
                        break
                    show_games_menu()
                    game_choice = int(input('maak uw keuze: ').strip())
                    match game_choice:
                        case 1:
                            remaining_balance = play_fruitmachine(remaining_balance)
                        case 2:
                            remaining_balance = play_roulette(remaining_balance)
                        case 0:
                            break
                        case _:
                            print('ongeldige keuze')
                            continue
            case 2:
                show_balance(remaining_balance)
                continue
            case 3:
                show_account(salutation, date_of_birth, age)
            case 0:
                print('Tot ziens!')
                break
            case _:
                print("ongeldige keuze")
                continue

    print(f"Uw definitieve eindsaldo is: €{remaining_balance:.2f}")
main()