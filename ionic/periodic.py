import dataclasses

# ionic.periodic
# by las-r

@dataclasses.dataclass
class Element:
    symbol: str
    name: str
    charges: tuple
    anion: str | None = None

@dataclasses.dataclass
class PolyatomicIon:
    formula: str
    name: str
    charges: tuple

element = {
    "H": Element("H", "hydrogen", (-1, 1), "hydride"),
    "He": Element("He", "helium", ()),

    "Li": Element("Li", "lithium", (1,)),
    "Be": Element("Be", "beryllium", (2,)),
    "B": Element("B", "boron", (3,), "boride"),
    "C": Element("C", "carbon", (-4,), "carbide"),
    "N": Element("N", "nitrogen", (-3,), "nitride"),
    "O": Element("O", "oxygen", (-2,), "oxide"),
    "F": Element("F", "fluorine", (-1,), "fluoride"),
    "Ne": Element("Ne", "neon", ()),

    "Na": Element("Na", "sodium", (1,)),
    "Mg": Element("Mg", "magnesium", (2,)),
    "Al": Element("Al", "aluminum", (3,)),
    "Si": Element("Si", "silicon", (-4, 4), "silicide"),
    "P": Element("P", "phosphorus", (-3,), "phosphide"),
    "S": Element("S", "sulfur", (-2,), "sulfide"),
    "Cl": Element("Cl", "chlorine", (-1,), "chloride"),
    "Ar": Element("Ar", "argon", ()),

    "K": Element("K", "potassium", (1,)),
    "Ca": Element("Ca", "calcium", (2,)),
    "Sc": Element("Sc", "scandium", (3,)),
    "Ti": Element("Ti", "titanium", (2, 3, 4)),
    "V": Element("V", "vanadium", (2, 3, 4, 5)),
    "Cr": Element("Cr", "chromium", (2, 3, 6)),
    "Mn": Element("Mn", "manganese", (2, 3, 4, 7)),
    "Fe": Element("Fe", "iron", (2, 3)),
    "Co": Element("Co", "cobalt", (2, 3)),
    "Ni": Element("Ni", "nickel", (2, 3)),
    "Cu": Element("Cu", "copper", (1, 2)),
    "Zn": Element("Zn", "zinc", (2,)),
    "Ga": Element("Ga", "gallium", (3,)),
    "Ge": Element("Ge", "germanium", (-4, 2, 4), "germanide"),
    "As": Element("As", "arsenic", (-3, 3, 5), "arsenide"),
    "Se": Element("Se", "selenium", (-2,), "selenide"),
    "Br": Element("Br", "bromine", (-1,), "bromide"),
    "Kr": Element("Kr", "krypton", ()),

    "Rb": Element("Rb", "rubidium", (1,)),
    "Sr": Element("Sr", "strontium", (2,)),
    "Y": Element("Y", "yttrium", (3,)),
    "Zr": Element("Zr", "zirconium", (4,)),
    "Nb": Element("Nb", "niobium", (3, 5)),
    "Mo": Element("Mo", "molybdenum", (2, 3, 4, 5, 6)),
    "Tc": Element("Tc", "technetium", (4, 7)),
    "Ru": Element("Ru", "ruthenium", (2, 3, 4)),
    "Rh": Element("Rh", "rhodium", (3,)),
    "Pd": Element("Pd", "palladium", (2, 4)),
    "Ag": Element("Ag", "silver", (1,)),
    "Cd": Element("Cd", "cadmium", (2,)),
    "In": Element("In", "indium", (3,)),
    "Sn": Element("Sn", "tin", (2, 4)),
    "Sb": Element("Sb", "antimony", (-3, 3, 5), "antimonide"),
    "Te": Element("Te", "tellurium", (-2, 4), "telluride"),
    "I": Element("I", "iodine", (-1,), "iodide"),
    "Xe": Element("Xe", "xenon", ()),

    "Cs": Element("Cs", "cesium", (1,)),
    "Ba": Element("Ba", "barium", (2,)),
    "La": Element("La", "lanthanum", (3,)),
    "Ce": Element("Ce", "cerium", (3, 4)),
    "Pr": Element("Pr", "praseodymium", (3, 4)),
    "Nd": Element("Nd", "neodymium", (3,)),
    "Pm": Element("Pm", "promethium", (3,)),
    "Sm": Element("Sm", "samarium", (2, 3)),
    "Eu": Element("Eu", "europium", (2, 3)),
    "Gd": Element("Gd", "gadolinium", (3,)),
    "Tb": Element("Tb", "terbium", (3, 4)),
    "Dy": Element("Dy", "dysprosium", (3,)),
    "Ho": Element("Ho", "holmium", (3,)),
    "Er": Element("Er", "erbium", (3,)),
    "Tm": Element("Tm", "thulium", (2, 3)),
    "Yb": Element("Yb", "ytterbium", (2, 3)),
    "Lu": Element("Lu", "lutetium", (3,)),
    "Hf": Element("Hf", "hafnium", (4,)),
    "Ta": Element("Ta", "tantalum", (5,)),
    "W": Element("W", "tungsten", (2, 3, 4, 5, 6)),
    "Re": Element("Re", "rhenium", (4, 7)),
    "Os": Element("Os", "osmium", (2, 3, 4)),
    "Ir": Element("Ir", "iridium", (3, 4)),
    "Pt": Element("Pt", "platinum", (2, 4)),
    "Au": Element("Au", "gold", (1, 3)),
    "Hg": Element("Hg", "mercury", (1, 2)),
    "Tl": Element("Tl", "thallium", (1, 3)),
    "Pb": Element("Pb", "lead", (2, 4)),
    "Bi": Element("Bi", "bismuth", (3, 5)),
    "Po": Element("Po", "polonium", (-2, 2, 4), "polonide"),
    "At": Element("At", "astatine", (-1,), "astatide"),
    "Rn": Element("Rn", "radon", ()),

    "Fr": Element("Fr", "francium", (1,)),
    "Ra": Element("Ra", "radium", (2,)),
    "Ac": Element("Ac", "actinium", (3,)),
    "Th": Element("Th", "thorium", (4,)),
    "Pa": Element("Pa", "protactinium", (4, 5)),
    "U": Element("U", "uranium", (3, 4, 5, 6)),
    "Np": Element("Np", "neptunium", (3, 4, 5, 6)),
    "Pu": Element("Pu", "plutonium", (3, 4, 5, 6)),
    "Am": Element("Am", "americium", (2, 3, 4)),
    "Cm": Element("Cm", "curium", (3,)),
    "Bk": Element("Bk", "berkelium", (3, 4)),
    "Cf": Element("Cf", "californium", (2, 3, 4)),
    "Es": Element("Es", "einsteinium", (2, 3)),
    "Fm": Element("Fm", "fermium", (2, 3)),
    "Md": Element("Md", "mendelevium", (2, 3)),
    "No": Element("No", "nobelium", (2, 3)),
    "Lr": Element("Lr", "lawrencium", (3,)),
    "Rf": Element("Rf", "rutherfordium", (4,)),
    "Db": Element("Db", "dubnium", (5,)),
    "Sg": Element("Sg", "seaborgium", (6,)),
    "Bh": Element("Bh", "bohrium", (7,)),
    "Hs": Element("Hs", "hassium", (8,)),
    "Mt": Element("Mt", "meitnerium", ()),
    "Ds": Element("Ds", "darmstadtium", ()),
    "Rg": Element("Rg", "roentgenium", ()),
    "Cn": Element("Cn", "copernicium", (2,)),
    "Nh": Element("Nh", "nihonium", ()),
    "Fl": Element("Fl", "flerovium", ()),
    "Mc": Element("Mc", "moscovium", ()),
    "Lv": Element("Lv", "livermorium", ()),
    "Ts": Element("Ts", "tennessine", ()),
    "Og": Element("Og", "oganesson", ())
}

polyatomic = {
    "NH4": PolyatomicIon("NH4", "ammonium", (1,)),
    "H3O": PolyatomicIon("H3O", "hydronium", (1,)),

    "OH": PolyatomicIon("OH", "hydroxide", (-1,)),
    "NO3": PolyatomicIon("NO3", "nitrate", (-1,)),
    "NO2": PolyatomicIon("NO2", "nitrite", (-1,)),
    "CN": PolyatomicIon("CN", "cyanide", (-1,)),
    "HCO3": PolyatomicIon("HCO3", "hydrogen carbonate", (-1,)),
    "CH3COO": PolyatomicIon("CH3COO", "acetate", (-1,)),

    "CO3": PolyatomicIon("CO3", "carbonate", (-2,)),
    "SO4": PolyatomicIon("SO4", "sulfate", (-2,)),
    "SO3": PolyatomicIon("SO3", "sulfite", (-2,)),
    "CrO4": PolyatomicIon("CrO4", "chromate", (-2,)),
    "Cr2O7": PolyatomicIon("Cr2O7", "dichromate", (-2,)),
    "O2": PolyatomicIon("O2", "peroxide", (-2,)),
    "C2O4": PolyatomicIon("C2O4", "oxalate", (-2,)),
    "HPO4": PolyatomicIon("HPO4", "hydrogen phosphate", (-2,)),

    "PO4": PolyatomicIon("PO4", "phosphate", (-3,)),
    "PO3": PolyatomicIon("PO3", "phosphite", (-3,)),
}