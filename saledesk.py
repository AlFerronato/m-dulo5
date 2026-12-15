
from collections import deque


class Inventory:
    def __init__(self, starting_quantities):
        self._quantities = starting_quantities.copy()

        for amount in self._quantities.values():
            if amount < 0:
                raise ValueError("Quantidade negativa")

    def quantity(self, sku):
        if sku not in self._quantities:
            raise ValueError("SKU desconhecido")

        return self._quantities[sku]

    def sell(self, sku, amount):
        self.quantity(sku)

        if amount <= 0:
            raise ValueError("Quantidade deve ser positiva")

        if amount > self._quantities[sku]:
            raise ValueError("Quantidade insuficiente")

        self._quantities[sku] -= amount

    def restore(self, sku, amount):
        self.quantity(sku)

        if amount <= 0:
            raise ValueError("Quantidade deve ser positiva")

        self._quantities[sku] += amount


class SaleDesk:
    def __init__(self, starting_quantities):
        self._inventory = Inventory(starting_quantities)
        self._pending = deque()
        self._history = []

    def quantity(self, sku):
        return self._inventory.quantity(sku)

    def submit(self, sku, amount):
        if amount <= 0:
            raise ValueError("Quantidade deve ser positiva")

        self._inventory.quantity(sku)

        self._pending.append((sku, amount))

        return len(self._pending)

    def process_next(self):
        if not self._pending:
            raise ValueError("Nenhum pedido pendente")

        pedido = self._pending.popleft()
        sku, amount = pedido

        self._inventory.sell(sku, amount)

        self._history.append((sku, amount))

        return self._inventory.quantity(sku)

    def undo_last(self):
        if not self._history:
            raise ValueError("Nenhuma venda para desfazer")

        sku, amount = self._history[-1]

        self._inventory.restore(sku, amount)

        self._history.pop()

        return self._inventory.quantity(sku)

    def pending_count(self):
        return len(self._pending)

    def undo_count(self):
        return len(self._history)
