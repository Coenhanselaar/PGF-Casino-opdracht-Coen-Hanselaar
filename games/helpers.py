from rich.console import Console

console = Console()

def ask_for_bet(balance):
    while True:
        try:
            bet_amount = float(input("Hoe veel wilt u inzetten: €"))
        except ValueError:
            console.print('[red]Ongeldige invoer. Voer een getal in[/red]')
            continue
        if bet_amount > balance:
            console.print('[red]Onvoldoende saldo. Probeer opnieuw[/red]')
        elif bet_amount <= 0:
            console.print('[red]Ongeldige invoer. Inzet moet groter zijn dan €0[/red]')
        else:
            return bet_amount
#todo gemeenschappelijke ask_menu_choice om veelvuldige try/excepts te vervangen