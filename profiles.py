from datetime import date
from config import ENTRANCE_FEE, CONSUMPTION_COST, COST_PER_GAME, MIN_AGE, DIVIDER


players = {}
current_player = None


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
        print(f'Toegang geweigerd. U bent onder de 18.\n')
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


def ask_full_name():
    first_name = input('Voer uw voornaam in: ').strip().capitalize()
    last_name = input('Voer uw achternaam in: ').strip().capitalize()
    return f'{first_name} {last_name}'


def initialize_player(total_cost):
    global current_player
    global players

    players = create_start_players()

    full_name = ask_full_name()
    current_player = full_name

    if full_name in players:
        profile = players[full_name]
        balance = profile["saldo"]
        salutation = determine_salutation(full_name, profile["gender"])
        print(
            '\n'
            'Casino de Gouden Driehoek\n'
            f'{DIVIDER * 25}\n'
            f'Welkom terug, {salutation}!\n'
            f'Uw huidige saldo: €{balance:.2f}\n'
        )
    else:
        create_account(total_cost, full_name)


def create_account(total_cost, name=None):
    global current_player
    if name is None:
        full_name = ask_full_name()
    else:
        full_name = name

    if full_name in players:
        print('Dit account bestaat al. Gebruik "Wissel account" om het te openen\n')
        return

    while True:
        date_of_birth = input('Voer hier uw geboortedatum in (dd-mm-yyyy): ').strip()
        result = check_age(date_of_birth)
        if result is not None:
            date_of_birth, age = result
            break

    gender = input('Voer hier uw geslacht in M/V/X: ').strip().upper()
    salutation = determine_salutation(full_name, gender)

    while True:
        try:
            starting_budget = float(input('Wat is uw startbudget: €').strip())
            if starting_budget <= total_cost + COST_PER_GAME:
                raise ValueError
        except ValueError:
            print(f'Ongeldige invoer of te laag startbudget. U heeft meer dan €{total_cost + COST_PER_GAME:.2f} nodig.\n')
            continue
        break

    balance = starting_budget - total_cost
    profile = {
        "naam": full_name,
        "geboortedatum": date_of_birth,
        "gender": gender,
        "saldo": balance,
        "gespeelde_spellen": {}
    }
    players[full_name] = profile
    current_player = full_name
    show_welcome_message(starting_budget, total_cost, balance, salutation)
    while True:
        overview_costs = input('Wilt u nog een apart kostenoverzicht (Y/N)?').strip().upper()
        if overview_costs in ('Y','N'):
            break
        print('ongeldige invoer. Kies "Y" of "N"')
    if overview_costs == 'Y':
        show_cost_overview(full_name, date_of_birth)


def show_welcome_message(starting_budget, total_fixed_costs, remaining_balance, salutation):

    # De controle op voldoende startbudget vindt eigenlijk al plaats in create_account().
    # Een nieuwe speler moet voldoende budget hebben voor de vaste kosten en de startkosten van minimaal één spel om uberhaupt te starten.
    # Hierdoor kan show_welcome_message() bij een nieuw account niet meer de melding 'Uw toegang is geweigerd' tonen.
    # De oorspronkelijke controle blijft voorlopig behouden ter referentie.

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


def get_current_balance():
    return players[current_player]["saldo"]


def update_current_balance(remaining_balance):
    players[current_player]["saldo"] = remaining_balance


def register_played_games(game_name):
    played_games = players[current_player]["gespeelde_spellen"]

    if game_name in played_games:
        played_games[game_name] += 1
    else:
        played_games[game_name] = 1


def show_account():
    profile = players[current_player]
    print()
    print(f'Uw naam: {profile["naam"]}')
    print(f'Uw saldo: €{profile["saldo"]:.2f}')
    print(f'Uw gespeelde spellen: {profile["gespeelde_spellen"]}')
    print(f'Beschikbare spelers: {list(players.keys())}\n')


def show_all_players():
    for naam, profiel in players.items():
        print(f'{naam}: €{profiel["saldo"]:.2f}\n')


def switch_account():
    global current_player
    full_name = ask_full_name()

    if full_name in players:
        current_player = full_name
        print(f'U bent nu ingelogd als {current_player}.\n')
    else:
        print('Account bestaat niet. Kies een geldig account.\n')
        return


def remove_account():
    global current_player

    if len(players) == 1:
        print("Er is maar één geldig account. Verwijderen is niet mogelijk\n")
        return

    full_name = ask_full_name()

    if full_name not in players:
        print("Account bestaat niet. Voer een bestaand account in\n")
        return

    del players[full_name]
    print(f'Account {full_name} is verwijderd.\n')

    if full_name == current_player:
        current_player = list(players.keys())[0]


def create_start_players():
    return {
        "Kees Klaploper": {
            "naam": "Kees Klaploper",
            "geboortedatum": "10-10-1950",
            "gender": "M",
            "saldo": 500.00,
            "gespeelde_spellen": {}
        },
        "Ziggy Zakgeld": {
            "naam": "Ziggy Zakgeld",
            "geboortedatum": "12-12-2008",
            "gender": "X",
            "saldo": 200.00,
            "gespeelde_spellen": {}
        },
        "Francien Flappen": {
            "naam": "Francien Flappen",
            "geboortedatum": "30-11-1948",
            "gender": "V",
            "saldo": 20000.00,
            "gespeelde_spellen": {}
        }
    }


def show_cost_overview(full_name, date_of_birth):
    total_cost = ENTRANCE_FEE + CONSUMPTION_COST
    print()
    print(f'Naam: {full_name}')
    print(f'Geboortedatum: {date_of_birth}')
    print(f'Entree: €{ENTRANCE_FEE:.2f}')
    print(f'Consumptie: €{CONSUMPTION_COST:.2f}')
    print(f'Totale vaste kosten: €{total_cost:.2f}')
    print(f'Kosten per gestart spel: €{COST_PER_GAME:.2f}')
    print()