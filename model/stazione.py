from dataclasses import dataclass


@dataclass
class Stazione:
    id: int
    nome: str
    localita: str
    altitudine: int
    binari: int
    attiva: bool

    def __eq__(self, other):
        return isinstance(other, Stazione) and self.id == other.id

    def __hash__(self):
        return hash(self.id)

    def __str__(self):
        return f"{self.nome} ({self.localita})"

    def __repr__(self):
        return f"{self.nome} ({self.localita})"