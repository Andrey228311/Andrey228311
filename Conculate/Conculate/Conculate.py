
def ask_namber(text):
    while True:
        try:
            return float(input(text).replace(",","."))
        except ValueError:
            print("Это не число, попробуйте еще раз")
            

buy = ask_namber("Цена закуки,₽: ")
sell = ask_namber("Цена продажи,₽: ")
costs = ask_namber("Расходы на 1шт.(доставка,упаковка,комиссия.тп.),₽: ")
qty = ask_namber("Количество, шт.: ")

profit = buy - costs - sell

print(f"Прибыль с 1 шт.: {profit:.0f} ₽")
print(f"Прибыль с партии: {profit * qty:.0f} ₽")
print(f"Маржа: {profit / sell * 100}:.")
print(f"Маржа: {profit / sell * 100}:.")