def ask_for_bet(balance):
    while True:
        try:
            bet_amount = float(input("Hoe veel wilt u inzetten: €"))
        except ValueError:
            print('Ongeldige invoer. Voer een getal in')
            continue
        if bet_amount > balance:
            print('Onvoldoende saldo. Probeer opnieuw')
        elif bet_amount <= 0:
            print('Ongeldige invoer. Inzet moet groter zijn dan €0')
        else:
            return bet_amount
#todo gemeenschappelijke ask_menu_choice om veelvuldige try/excepts te vervangen