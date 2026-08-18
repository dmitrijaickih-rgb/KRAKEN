from blockchain import Blockchain, Block
import time
import random

# Создаем сеть
b2 = Blockchain()

# Твой персональный адрес (кошелек)
MY_ADDRESS = "KRAKEN_MINER_01"

print(f"🔥 KRAKEN MINER v2.0 запущен")
print(f"🔑 Твой адрес: {MY_ADDRESS}")
print(f"⚡ Сложность сети: {b2.difficulty}")

# Майним 10 блоков для разогрева
for i in range(1, 11):
    print(f"\n⛏️  Майним блок {i}...")
    
    # Создаем транзакцию
    tx = f"Перевод:{MY_ADDRESS}: Награда за блок"
    new_block = Block(i, [tx], b2.get_last_block().hash)
    
    # Добавляем блок
    b2.add_block(new_block)
    
    # Вывод информации
    print(f"✅ Блок {i} добыт! Ранг: {new_block.tier}")
    print(f"💰 Твой баланс: {b2.get_balance(MY_ADDRESS)} KRAKEN")
    print(f"🕒 Время: {round(time.time() - new_block.timestamp, 2)} сек")
    
    time.sleep(1)