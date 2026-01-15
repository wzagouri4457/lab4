seuil = 10 # Seuil de réussite

try:
    note = float(input("Entrez la note de l'étudiant : "))
except ValueError:
    print("Saisie invalide.")
    exit(1)
if note < 0 or note > 20:
    print("La note doit être comprise entre 0 et 20.")
elif note < 7:
    print("L'étudiant est recalé.")
elif note < 10:
    print("L'étudiant peut passer l'épreuve de rattrapage.")
elif note < 12:
    print("L'étudiant est admis avec mention Passable.")
elif note < 14:
    print("L'étudiant est admis avec mention Assez Bien.")
elif note < 16:
    print("L'étudiant est admis avec mention Bien.")
else:
    print("L'étudiant est admis avec mention Très Bien.")