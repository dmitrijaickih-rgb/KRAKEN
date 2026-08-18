from blockchain import Blockchain

b2 = Blockchain()
address = input("Введи адрес кошелька: ")
print(f"Баланс: {b2.get_balance(address)} KRAKEN")