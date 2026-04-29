import random

print("=== Generator de Parole ===\n")

nume = input("Nume de familie: ").strip()
prenume = input("Prenume: ").strip()
numar_norocos = input("Numărul tău norocos: ").strip()
animal = input("Animalul tău favorit în engleză: ").strip().capitalize()

if not nume or not prenume or not numar_norocos or not animal:
    print("❌ Te rog completează toate câmpurile!")
    input("\nApasă Enter ca să ieși...")
    exit()

# Litere disponibile doar din nume + prenume
litere_mici = list((nume + prenume).lower())
litere_mari = list((nume + prenume).upper())

print(f"\nSe generează 8 parole...\n")

parole = []

for i in range(8):
    lungime = random.randint(10, 14)
    
    parola = ""
    
    # Litere din nume și prenume
    for _ in range(random.randint(3, 6)):
        if random.random() < 0.45:
            if litere_mari:
                parola += random.choice(litere_mari)
        else:
            if litere_mici:
                parola += random.choice(litere_mici)
    
    # Adăugăm numărul norocos
    if numar_norocos:
        parola += numar_norocos[:random.randint(1, min(3, len(numar_norocos)))]
    
    # Adăugăm animalul EXPLICIT
    animal_part = animal[:random.randint(3, len(animal))]
    if random.random() < 0.5:
        animal_part = animal_part.upper()
    
    parola += animal_part
    
    # Ajustăm lungimea
    while len(parola) < lungime:
        if litere_mici:
            parola += random.choice(litere_mici)
    while len(parola) > lungime:
        parola = parola[:-1]
    
    # Simbol la final
    if random.random() < 0.7:
        parola += random.choice("!@#$")
    
    parole.append(parola)

# Afișăm parolele
print("="*65)
print("        Cele 8 parole generate")
print("="*65)

for i, parola in enumerate(parole, 1):
    lung = len(parola)
    if lung >= 13:
        status = "✅ Foarte bună"
    elif lung >= 11:
        status = "👍 Bună"
    else:
        status = "🟡 Medie"
    
    print(f"{i:2d}. {parola:<38}   ({lung} caractere)   {status}")

print("\n" + "-"*65)
print("Sfat: Alege parolele cu 13 sau 14 caractere.")
print("-"*65)

input("\nApasă Enter ca să închizi programul...")