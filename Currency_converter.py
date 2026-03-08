import requests


def convertor_valutar():
    print("CONVERTOR VALUTAR")


    from_curr = input("Din ce valuta (ex: RON, EUR, USD): ").upper().strip()
    to_curr = input("In ce valuta (ex: USD, EUR, GBP): ").upper().strip()

    try:
        suma = float(input(f"Suma in {from_curr}: "))
    except ValueError:
        print("Eroare: Te rog introdu un numar valid pentru suma.")
        return

    # Apel API exchangerate-api.com)
    url = f"https://open.er-api.com/v6/latest/{from_curr}"

    try:
        response = requests.get(url)

        response.raise_for_status()

        data = response.json()


        if data.get("result") == "success":
            ratele = data.get("rates", {})

            if to_curr in ratele:
                curs = ratele[to_curr]
                rezultat = suma * curs
                print("\n" + "=" * 30)
                print(f"{suma:.2f} {from_curr} = {rezultat:.2f} {to_curr}")
                print(f"Curs actual: 1 {from_curr} = {curs:.4f} {to_curr}")
                print("=" * 30)
            else:
                print(f"\nEroare: Valuta '{to_curr}' nu a fost gasita.")
                print("Valute disponibile (primele 10):", list(ratele.keys())[:10])
        else:
            print("\nEroare: API-ul nu a recunoscut valuta de baza (Base Currency).")

    except requests.exceptions.RequestException as e:
        print(f"\nEroare de retea: Nu ma pot conecta la internet. ({e})")
    except Exception as e:
        print(f"\nA aparut o eroare neasteptata: {e}")


if __name__ == "__main__":
    convertor_valutar()