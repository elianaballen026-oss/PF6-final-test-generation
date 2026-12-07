import requests


def dish_fetch(num):
  url = f"https://api-colombia.com/api/v1/TypicalDish/{num}"
  response = requests.get(url)
  return response.json()


def main():
    print("¡Bienvenido al menú de platos típicos!")
    num = int(input("Ingresa el número del plato: "))
    plato = dish_fetch(num)
    print(f"Plato: {plato.get('name')}")
    print(f"Descripción: {plato.get('description')}")


if __name__ == "__main__":
    main()