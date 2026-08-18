import json
import time
import random
import asyncio
from config import *
from cryptography.fernet import Fernet

# Генерируем ключ для шифрования транзакций (уникальный для каждого запуска)
cipher_key = Fernet.generate_key()
cipher = Fernet(cipher_key)

class Block:
    def __init__(self, index, transactions, prev_hash, nonce=0):
        self.index = index
        self.timestamp = time.time()
        self.transactions = transactions
        self.prev_hash = prev_hash
        self.nonce = nonce
        self.tier = self._calculate_tier()  # Ранг монеты
        self.hash = self._compute_hash()

    def _calculate_tier(self):
        roll = random.random() * 100
        if roll < 0.1:
            return "KRAKEN_CLAW"
        elif roll < 1.0:
            return "PLATINUM"
        elif roll < 10.0:
            return "GOLD"
        elif roll < 30.0:
            return "SILVER"
        else:
            return "IRON"

    def _compute_hash(self):
        data = f"{self.index}{self.timestamp}{self.transactions}{self.prev_hash}{self.nonce}{self.tier}"
        return hash_block(data)

    def proof_of_work(self, difficulty):
        """Поиск хеша с заданным количеством нулей (защита от 51%)"""
        target = "0" * difficulty
        while not self.hash.startswith(target):
            self.nonce += 1
            self.hash = self._compute_hash()
        return True

class Blockchain:
    def __init__(self):
        self.chain = []
        self.pending_transactions = []
        self.difficulty = BASE_DIFFICULTY
        self._create_genesis()

    def _create_genesis(self):
        genesis = Block(0, [GENESIS_TEXT], "0")
        genesis.proof_of_work(self.difficulty)
        self.chain.append(genesis)

    def get_last_block(self):
        return self.chain[-1]

    def add_block(self, new_block):
        new_block.prev_hash = self.get_last_block().hash
        new_block.proof_of_work(self.difficulty)
        self.chain.append(new_block)

        # Автоматическое усложнение (защита от 51%)
        if len(self.chain) % 1000 == 0 and self.difficulty < MAX_DIFFICULTY:
            self.difficulty += 1
            print(f"🔒 Сложность повышена до {self.difficulty}")

    def get_balance(self, address):
        """Подсчет баланса кошелька"""
        balance = 0
        for block in self.chain:
            for tx in block.transactions:
                if tx.startswith(f"Перевод:{address}"):
                    balance += 1
        return balance

    def encrypt_transaction(self, data):
        """Шифрование транзакции для защиты от перехвата"""
        return cipher.encrypt(data.encode()).hex()

    def decrypt_transaction(self, encrypted):
        """Расшифровка"""
        return cipher.decrypt(bytes.fromhex(encrypted)).decode()