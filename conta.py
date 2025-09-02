# conta.py

class ContaBancaria:
    def __init__(self, titular):
        self.titular = titular
        self.saldo = 0

    def exibir_saldo(self):
        print(f"Titular: {self.titular} | Saldo: R${self.saldo:.2f}")

# Teste simples
if __name__ == "__main__":
    conta = ContaBancaria("Maria")
    conta.exibir_saldo()
