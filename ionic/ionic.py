import dataclasses
import math
from . import periodic

# ionic
# by las-r

@dataclasses.dataclass
class Ion:
    atom: periodic.Element | periodic.PolyatomicIon
    charge: int

    def formula(self, count=1):
        formula = self.atom.formula if isinstance(self.atom, periodic.PolyatomicIon) else self.atom.symbol
        if isinstance(self.atom, periodic.PolyatomicIon) and count > 1:
            formula = f"({formula})"
        if count > 1:
            formula += str(count)
        return formula

@dataclasses.dataclass
class IonicCompound:
    cation: Ion
    anion: Ion
    cationCount: int = dataclasses.field(init=False)
    anionCount: int = dataclasses.field(init=False)

    def __post_init__(self):
        if self.cation.charge <= 0 or self.anion.charge >= 0:
            raise ValueError("Invalid ion charges")
        if self.cation.charge not in self.cation.atom.charges or self.anion.charge not in self.anion.atom.charges:
            raise ValueError("Invalid element charge")
        r = math.gcd(abs(self.cation.charge), abs(self.anion.charge))
        self.cationCount = abs(self.anion.charge) // r
        self.anionCount = abs(self.cation.charge) // r
        if self.cation.charge * self.cationCount + self.anion.charge * self.anionCount != 0:
            raise ValueError("Charges aren't balanced")

    @property
    def formula(self):
        return self.cation.formula(self.cationCount) + self.anion.formula(self.anionCount)

    @property
    def name(self):
        cation = self.cation.atom
        anion = self.anion.atom
        anionName = anion.name if isinstance(anion, periodic.PolyatomicIon) else anion.anion
        if isinstance(cation, periodic.PolyatomicIon):
            return f"{cation.name.capitalize()} {anionName}"
        if len(cation.charges) == 1:
            return f"{cation.name.capitalize()} {anionName}"
        numerals = ("", "I", "II", "III", "IV", "V", "VI", "VII")
        return f"{cation.name.capitalize()}({numerals[abs(self.cation.charge)]}) {anionName}"

    @property
    def equation(self, v=False):
        return (
            f"{self.cationCount if self.cationCount != 1 else ''}{self.cation.formula()}^{abs(self.cation.charge) if abs(self.cation.charge) != 1 else ''}+"
            f" + {self.anionCount if self.anionCount != 1 else ''}{self.anion.formula()}^{abs(self.anion.charge) if abs(self.anion.charge) != 1 else ''}-"
            f" -> {self.formula}"
        )