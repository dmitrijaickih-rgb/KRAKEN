import hashlib
import time

# ========== ЖЕСТКИЕ ПАРАМЕТРЫ (МЕНЯТЬ ТОЛЬКО ДО ЗАПУСКА) ==========
NETWORK_NAME = "KRAKEN"
GENESIS_TEXT = "KRAKEN AWAKENS. THE OLD WORLD ENDS."

# Лимиты
TOTAL_SUPPLY = 21_000_000_000  # 21 миллиард монет
BLOCK_TIME = 2  # Секунд между блоками
MAX_BLOCK_SIZE = 100 * 1024 * 1024  # 100 МБ

# Майнинг
INITIAL_REWARD = 1000  # Награда за блок (в 20 раз выше биткоина)
HALVING_INTERVAL = 210000  # Халвинг каждые 210 000 блоков
HALVING_RATE = 2  # Урезание награды в 2 раза

# Сложность (защита от 51% атаки)
BASE_DIFFICULTY = 4  # Базовое количество символов для поиска
MAX_DIFFICULTY = 8  # Максимальная сложность (автоматически поднимается)

# Ранги монет (шансы в процентах)
TIER_CHANCES = {
    "IRON": 70.0,
    "SILVER": 20.0,
    "GOLD": 9.0,
    "PLATINUM": 0.9,
    "KRAKEN_CLAW": 0.1
}

# Целевой оборот для "Пробуждения" (триггер)
GLOBAL_DEBT_TARGET = 353_000_000_000_000  # 353 трлн долларов

# ========== КРИПТОГРАФИЧЕСКАЯ СОЛЬ (ЗАЩИТА ОТ ВЗЛОМА) ==========
SALT = hashlib.sha256(b"KRAKEN_SALT_2026").hexdigest()

# ========== ФУНКЦИЯ ХЕШИРОВАНИЯ (УСИЛЕННАЯ) ==========
def hash_block(data):
    return hashlib.sha3_256((str(data) + SALT).encode()).hexdigest()