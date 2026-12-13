import ionic

salt = ionic.IonicCompound(
    ionic.Ion(ionic.periodic.element["Fe"], 3), 
    ionic.Ion(ionic.periodic.polyatomic["SO4"], -2)
)

print(salt.equation())
print(salt.name())