kitob = {
    "Ali": "+998901234567",
    "Aziza": "+998912345678",
    "Shavkat": "+998933456789",
    "Nozima": "+998944567890"
}

saralangan = sorted(kitob.items(), key=lambda p: len(p[0]))

for ism, raqam in saralangan:
    print(f"{ism}: {raqam}")
