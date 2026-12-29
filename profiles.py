from datetime import date, datetime
from config import ENTRANCE_FEE, CONSUMPTION_COST, COST_PER_GAME, MIN_AGE
from rich.console import Console, Group
from rich.table import Table
from rich.panel import Panel

console = Console()

players = {}
current_player = None


def check_age(date_of_birth):
    today = date.today()
    try:
        birthdate_value = datetime.strptime(date_of_birth, "%d-%m-%Y").date()
        if birthdate_value > today:
            raise ValueError
    except ValueError:
        console.print('[red]Voer een geldige geboortedatum in.[/red]')
        return None
    age = today.year - birthdate_value.year
    if birthdate_value.month > today.month:
        age -= 1
    elif birthdate_value.month == today.month:
        if birthdate_value.day > today.day:
            age -= 1
    if age < MIN_AGE:
        console.print('[red]Toegang geweigerd. U bent onder de 18.[/red]\n')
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
    if len(players) == 0:
        players = create_start_players()
    while True:
        full_name = ask_full_name()

        if full_name in players:
            profile = players[full_name]
            while True:
                password_check = input('Voer het wachtwoord in of klik op "Enter" om terug te gaan: ')
                if password_check == profile["wachtwoord"]:
                    current_player = full_name
                    console.print(f'\nU bent nu ingelogd als [cyan]{current_player}.[/cyan]\n')
                    balance = profile["saldo"]
                    salutation = determine_salutation(full_name, profile["gender"])
                    welcome_text = (

                        f'\nWelkom terug, {salutation}!\n'
                        f'Uw huidige saldo: €{balance:.2f}\n'
                    )
                    console.print()
                    console.print(Panel.fit(welcome_text, title='Casino de Gouden Driehoek'))
                    return
                elif password_check == "":
                    break
                else:
                    console.print('[red]Onjuist wachtwoord.[/red] Probeer opnieuw of klik op "Enter" om terug te gaan.\n')
                    continue
        else:
            create_account(total_cost, full_name)
            return


def create_account(total_cost, name=None):
    global current_player
    if name is None:
        full_name = ask_full_name()
    else:
        full_name = name

    if full_name in players:
        console.print('[red]Dit account bestaat al. Gebruik "Wissel account" om het te openen[/red]\n')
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
        password = input('Voer hier uw wachtwoord in: ').strip()
        password_check = input('Herhaal het wachtwoord: ').strip()
        try:
            if not password or password != password_check:
                raise ValueError
        except ValueError:
            console.print('[red]Wachtwoord mag niet leeg zijn en beide invoeren moeten overeenkomen.[/red]\n')
            continue
        break
    while True:
        try:
            starting_budget = float(input('Wat is uw startbudget: €').strip())
            if starting_budget <= total_cost + COST_PER_GAME:
                raise ValueError
        except ValueError:
            console.print(f'[red]Ongeldige invoer of te laag startbudget. U heeft meer dan €{total_cost + COST_PER_GAME:.2f} nodig.[/red]\n')
            continue
        break

    balance = starting_budget - total_cost
    profile = {
        "naam": full_name,
        "geboortedatum": date_of_birth,
        "leeftijd": age,
        "gender": gender,
        "wachtwoord": password,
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
        console.print('[red]ongeldige invoer. Kies [b]"Y"[/b] of [b]"N"[/b][/red]')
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
    welcome_text = (
        f"\n{greeting}{salutation}\n"
        '\n'
        f'Startbudget: €{starting_budget:.2f}\n'
        f'Vaste kosten: €{total_fixed_costs:.2f}\n'
        f'Saldo: €{remaining_balance:.2f}\n'
        '\n'
        f'{message}'
    )
    console.print()
    console.print(Panel.fit(welcome_text, title='Casino de Gouden Driehoek'))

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
    console.print(
        Panel.fit(
    f'Uw naam: {profile["naam"]}\n'
            f'Uw saldo: €{profile["saldo"]:.2f}\n'
            f'Uw gespeelde spellen: {profile["gespeelde_spellen"]}\n'
            f'Beschikbare spelers: {list(players.keys())}\n'
            ,title="Casino de Gouden Driehoek - Spelers"
        )
    )


def show_all_players():
    table = Table(expand=True)
    table.add_column("Speler")
    table.add_column("Saldo")

    for naam, profiel in players.items():
        table.add_row(naam, f'€{profiel["saldo"]:.2f}')
    console.print(
        Panel.fit(table, title="Casino de Gouden Driehoek - Spelers")
    )

def switch_account():
    global current_player
    if len(players) == 1:
        console.print('[red]Er is maar één account aanwezig. Wisselen is niet mogelijk[/red]\n')
        return
    full_name = ask_full_name()
    if full_name == current_player:
        console.print(f'[yellow]U bent al ingelogd als {current_player}[/yellow]')
        return
    if full_name in players:
        profile = players[full_name]
        password_check = input('Voer het wachtwoord in: ')
        if password_check == profile["wachtwoord"]:
            current_player = full_name
            console.print(f'\nU bent nu ingelogd als [cyan]{current_player}.[/cyan]\n')
        else:
            console.print('[red]Onjuist wachtwoord. Account is niet gewijzigd.[/red]\n')
            return
    else:
        console.print('[red]Account bestaat niet. Kies een geldig account.[/red]\n')



def remove_account():
    global current_player

    if len(players) == 1:
        console.print("[red]Er is maar één geldig account. Verwijderen is niet mogelijk[/red]\n")
        return

    full_name = ask_full_name()

    if full_name not in players:
        console.print("[red]Account bestaat niet. Voer een bestaand account in[/red]\n")
        return

    profile = players[full_name]
    password_check = input('Voer het wachtwoord in: ')

    if password_check == profile["wachtwoord"]:
        del players[full_name]
        console.print(f'Account [cyan]{full_name}[/cyan] is verwijderd.\n')
    else:
        console.print('[red]Onjuist wachtwoord. Account is niet verwijderd.[/red]\n')
        return

    if full_name == current_player:
        console.print('[red]Actief account verwijderd. Log in met een ander account, of maak een account aan[/red]')
        current_player = None
        return True

def create_start_players():
    return {
        "Kees Klaploper": {
            "naam": "Kees Klaploper",
            "geboortedatum": "10-10-1950",
            "leeftijd": 76,
            "gender": "M",
            "wachtwoord": "Welkom123",
            "saldo": 500.00,
            "gespeelde_spellen": {}
        },
        "Ziggy Zakgeld": {
            "naam": "Ziggy Zakgeld",
            "geboortedatum": "12-12-2008",
            "leeftijd": 18,
            "gender": "X",
            "wachtwoord": "Papasgeld",
            "saldo": 200.00,
            "gespeelde_spellen": {}
        },
        "Francien Flappen": {
            "naam": "Francien Flappen",
            "geboortedatum": "30-11-1948",
            "leeftijd": 78,
            "gender": "V",
            "wachtwoord": "Flappentappen",
            "saldo": 20000.00,
            "gespeelde_spellen": {}
        }
    }


def show_cost_overview(full_name, date_of_birth):
    total_cost = ENTRANCE_FEE + CONSUMPTION_COST
    player_info = (
        f'\nNaam: {full_name}\n'
        f'Geboortedatum: {date_of_birth}\n'
    )
    table = Table(expand=True)
    table.add_column("Post")
    table.add_column("Kosten")
    table.add_row("Entree", f"€{ENTRANCE_FEE:.2f}")
    table.add_row("Consumptie", f"€{CONSUMPTION_COST:.2f}")
    table.add_row("Totale vaste kosten", f"€{total_cost:.2f}")
    table.add_row("Extra kosten per gestart spel", f"€{COST_PER_GAME:.2f}")
    console.print(
        Panel.fit(
            Group(player_info, table),
            title="Casino de Gouden Driehoek - Kostenoverzicht"
        )
    )

