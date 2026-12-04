# ==========================================
# SPOTIFY ADMIN PANEL v0.2 (STABLE)
# Skriven av: Linus och Sam (Linus är på semester)
# ==========================================

# --- TESTDATA ---
användare = ["Janne", "Linus", "Sara", "Alex", "Sam"]
användar_åldrar = [27, 24, 19, 31]

låtar = [
    "The Weeknd - Blinding Lights",
    "Avicii - Levels",
    "ABBA - Dancing Queen",
    "Darude - Sandstorm",
    "Toby Fox - Finale",
]
låt_längder = [200, 199, 230, 225, 112]  # Längd i sekunder

min_spellista = []
min_spellista_längder = []

rabattkoder = {
    "WRAPPED26": 0.8,
    "STUDENT": 0.5,
    "INGEN": 1.0,
    "WAWA": 0.1
}

def validera_ny_användare(namn, ålder):
    try:
        if namn and ålder >= 13:
            användare.append(namn)
            användar_åldrar.append(ålder)
        else:
            raise ValueError
    except ValueError:
        print("Användaren behöver ett namn och måste vara över 13 år gammal.")

def beräkna_royalty(antal_spelningar, antal_artister, år):
    try:
        if antal_spelningar > 0 and antal_artister > 0 and år > 2006:
            total_pott = antal_spelningar * 0.04
            return total_pott / antal_artister
        else:
            return ValueError
    except ValueError:
        print("Du måste skriva in heltal som är över noll. Årtal kan inte vara under 2006.")

def visa_användare():
    print("\n--- Registrerade användare ---")
    for i in range(len(användare)):
        print(f"{i}: {användare[i]}")
    
    while True:
        try:
            val = int(input("Välj index för att se ålder: "))
            if val >= 0 and val <= len(användare):
                print(f"{användare[val]} är {användar_åldrar[val]} år gammal.")
                break
            else:
                raise ValueError
        except IndexError, ValueError:
            print("Du behöver skriva ett nummer från 0 till",str(len(användare)-1)+".")
        except KeyboardInterrupt:
            print("Programmet avbröts.")


def skapa_användare():
    try:
        namn = input("Ange namn på ny användare: ")
        ålder = int(input("Ange ålder: "))
        if ålder > 0:
            validera_ny_användare(namn, ålder)
            if namn and ålder >= 13:
                print(f"Användaren {namn} har lagts till!")
        else:
            raise ValueError
    except ValueError:
        print("Ålder måste vara heltal och får inte vara negativ.")
    except KeyboardInterrupt:
        print("Programmet avbröts.")

def lägg_till_i_spellista():
    print("\n--- Tillgängliga låtar ---")
    try:
        for i in range(len(låtar)):
            print(f"{i}: {låtar[i]} ({låt_längder[i]} sek)")
        
        val = int(input("Välj låtnummer att lägga till: "))
        if val >= 0 and val <= len(låtar):
            min_spellista.append(låtar[val])
            min_spellista_längder.append(låt_längder[val])
            print(f"La till '{låtar[val]}' i din spellista.")
        else:
            raise ValueError
    except ValueError, IndexError:
        print("Du behöver skriva ett nummer från 0 till",str(len(låtar)-1)+".")
    except KeyboardInterrupt:
        print("Programmet avbröts.")
    

def visa_spellista():
    print("\n--- Din spellista ---")
    for i in range(len(min_spellista)):
        print(f"- {min_spellista[i]} ({min_spellista_längder[i]} sek)")
    try:
        snitt = sum(min_spellista_längder) / len(min_spellista_längder)
        print(f"Totalt {len(min_spellista)} låtar. Snittlängd: {snitt:.1f} sekunder.")
    except ZeroDivisionError:
        print("Din spellista är tom.")

def skapa_ny_låt():
    try:
        titel = input("Ange artist och låttitel: ")
        sekunder = int(input("Ange längd i sekunder: "))
    
        if sekunder > 0:
            låtar.append(titel)
            låt_längder.append(sekunder)
            print("Låten sparades!")
        else:
            raise ValueError
    except ValueError:
        print("Du måste skriva ett heltal som är över noll.")
    except KeyboardInterrupt:
        print("Programmet avbröts.")

def köpa_premium():
    pris = 119
    try:
        kod = input("Ange rabattkod (t.ex. STUDENT eller INGEN): ").upper()
    

        slutpris = pris * rabattkoder[kod]
        print(f"Ditt pris för Spotify Premium blir: {slutpris:.2f} kr/mån.")
    except KeyError:
        print("Koden hittades inte.")
    except KeyboardInterrupt:
        print("Programmet avbröts.")

def hantera_royalty():
    try:
        spelningar = int(input("Antal spelningar: "))
        artister = int(input("Antal artister som delar på låten: "))
        år = int(input("Vilket år gäller utbetalningen? "))

        summa = beräkna_royalty(spelningar, artister, år)
        print(f"Utbetalning per artist: {summa:.2f} kr")
    except ValueError, TypeError:
         print("Du måste skriva in heltal som är över noll. Årtal kan inte vara under 2006.")
    except KeyboardInterrupt:
        print("Programmet avbröts.")

def main():
    while True:
        print("\n=== SPOTIFY ADMIN PANEL v0.1 ===")
        print("1. Visa användare")
        print("2. Registrera ny användare")
        print("3. Lägg till låt i spellista")
        print("4. Visa spellista & snittlängd")
        print("5. Lägg till ny låt i systemet")
        print("6. Köp Premium med rabattkod")
        print("7. Beräkna artist-royalty")
        print("0. Avsluta")

        try:
            val = input("\nVälj ett alternativ: ")
        except KeyboardInterrupt:
            print("Programmet avbröts.")
            val = "Error"
        
        if val == "1":
            visa_användare()
        elif val == "2":
            skapa_användare()
        elif val == "3":
            lägg_till_i_spellista()
        elif val == "4":
            visa_spellista()
        elif val == "5":
            skapa_ny_låt()
        elif val == "6":
            köpa_premium()
        elif val == "7":
            hantera_royalty()
        elif val == "0":
            print("Stänger ner systemet. Bra jobbat!")
            break
        else:
            print("Ogiltigt menyval, försök igen.")

main()
