
#  ANALYSEUR D'INSCRIPTIONS, DE NOTES ET DE COHERENCE PEDAGOGIQUE

donnees = [
    ("Sara", "Math", 12, "G1"),
    ("Sara", "Info", 14, "G1"),
    ("Ahmed", "Math", 9, "G2"),
    ("Adam", "Chimie", 18, "G1"),
    ("Sara", "Math", 11, "G1"),
    ("Bouchra", "Info", "abc", "G2"),
    ("", "Math", 10, "G1"),
    ("Yassine", "Info", 22, "G2"),
    ("Ahmed", "Info", 13, "G2"),
    ("Adam", "Math", None, "G1"),
    ("Sara", "Chimie", 16, "G1"),
    ("Adam", "Info", 7, "G1"),
    ("Ahmed", "Math", 9, "G2"),
    ("Hana", "Physique", 15, "G3"),
    ("Hana", "Math", 8, "G3"),
]

# PARTIE 1 : NETTOYAGE ET VALIDATION

def valider(enregistrement):
    nom, matiere, note, groupe = enregistrement

    if not nom or not isinstance(nom, str) or nom.strip() == "":
        return (False, "raison : nom erroné")

    if not matiere or not isinstance(matiere, str) or matiere.strip() == "":
        return (False, "raison : matière erronée")

    if not groupe or not isinstance(groupe, str) or groupe.strip() == "":
        return (False, "raison : groupe erroné")

    if note is None:
        return (False, "raison : note erronée")

    try:
        note_float = float(note)
    except (ValueError, TypeError):
        return (False, "raison : note erronée")

    if note_float < 0 or note_float > 20:
        return (False, "raison : note erronée")

    return (True, "")


valides = []
erreurs = []
doublons_exact = set()
vus = []

for enr in donnees:
    est_valide, raison = valider(enr)

    if est_valide:
        nom, matiere, note, groupe = enr
        enr_nettoye = (nom, matiere, float(note), groupe)

        if enr_nettoye in vus:
            doublons_exact.add(enr_nettoye)
        else:
            vus.append(enr_nettoye)
            valides.append(enr_nettoye)
    else:
        erreurs.append({"ligne": enr, "raison": raison})


print("=" * 55)
print("PARTIE 1 : NETTOYAGE ET VALIDATION")
print("=" * 55)

print("\nDonnees valides :")
for v in valides:
    print(" ", v)

print("\nErreurs detectees :")
for e in erreurs:
    print(f"  Ligne : {e['ligne']}  =>  {e['raison']}")

print("\nDoublons exacts :")
for d in doublons_exact:
    print(" ", d)

# PARTIE 2 : STRUCTURATION

#matières distinctes
matieres_distinctes = set()
for nom, matiere, note, groupe in valides:
    matieres_distinctes.add(matiere)

# Dictionnaire hiérarchique
notes_par_etudiant = {}
for nom, matiere, note, groupe in valides:
    if nom not in notes_par_etudiant:
        notes_par_etudiant[nom] = {}
    if matiere not in notes_par_etudiant[nom]:
        notes_par_etudiant[nom][matiere] = []
    notes_par_etudiant[nom][matiere].append(note)

# Regroupement par groupe pédagogique
etudiants_par_groupe = {}
for nom, matiere, note, groupe in valides:
    if groupe not in etudiants_par_groupe:
        etudiants_par_groupe[groupe] = set()
    etudiants_par_groupe[groupe].add(nom)


print("\n")
print("=" * 55)
print("PARTIE 2 : STRUCTURATION")
print("=" * 55)

print("\nMatieres distinctes :", matieres_distinctes)

print("\nNotes par etudiant par matiere :")
for etudiant, matieres in notes_par_etudiant.items():
    print(f"  {etudiant} :")
    for mat, notes in matieres.items():
        print(f"    {mat} -> {notes}")

print("\nEtudiants par groupe :")
for grp, etudiants in etudiants_par_groupe.items():
    print(f"  {grp} : {etudiants}")

# PARTIE 3 : CALCULS ET STATISTIQUES

def somme_recursive(liste):
    if len(liste) == 0:
        return 0
    return liste[0] + somme_recursive(liste[1:])

def moyenne(liste):
    if len(liste) == 0:
        return 0
    return somme_recursive(liste) / len(liste)


print("\n")
print("=" * 55)
print("PARTIE 3 : CALCULS ET STATISTIQUES")
print("=" * 55)

print("\nMoyennes par etudiant :")
for etudiant, matieres in notes_par_etudiant.items():
    toutes_notes = []
    print(f"\n  {etudiant} :")
    for mat, notes in matieres.items():
        moy_mat = moyenne(notes)
        toutes_notes.extend(notes)
        print(f"    {mat} : moyenne = {moy_mat:.2f}")
    moy_generale = moyenne(toutes_notes)
    print(f"    => Moyenne generale : {moy_generale:.2f}")

# PARTIE 4 : ANALYSE AVANCEE ET DETECTION D'ANOMALIES

alertes = {
    "notes_multiples":    [],   # anomalie 1
    "profil_incomplet":   [],   # anomalie 2
    "groupes_faibles":    [],   # anomalie 3
    "ecart_important":    [],   # anomalie 4
}

SEUIL_GROUPE_FAIBLE = 10.0
SEUIL_ECART = 10.0

# Anomalie 1 : etudiant avec plus d'une note pour la meme matiere
for etudiant, matieres in notes_par_etudiant.items():
    for mat, notes in matieres.items():
        if len(notes) > 1:
            alertes["notes_multiples"].append({
                "etudiant": etudiant,
                "matiere": mat,
                "notes": notes
            })

# Anomalie 2 : profil incomplet (n'a pas de notes dans toutes les matieres)
for etudiant, matieres in notes_par_etudiant.items():
    matieres_etudiant = set(matieres.keys())
    if matieres_etudiant != matieres_distinctes:
        manquantes = matieres_distinctes - matieres_etudiant
        alertes["profil_incomplet"].append({
            "etudiant": etudiant,
            "matieres_manquantes": manquantes
        })

# Anomalie 3 : groupe avec moyenne generale faible
for grp, etudiants in etudiants_par_groupe.items():
    toutes_notes_groupe = []
    for etudiant in etudiants:
        for mat, notes in notes_par_etudiant[etudiant].items():
            toutes_notes_groupe.extend(notes)
    moy_groupe = moyenne(toutes_notes_groupe)
    if moy_groupe < SEUIL_GROUPE_FAIBLE:
        alertes["groupes_faibles"].append({
            "groupe": grp,
            "moyenne": round(moy_groupe, 2)
        })

# Anomalie 4 : ecart important entre note min et note max
for etudiant, matieres in notes_par_etudiant.items():
    toutes_notes = []
    for notes in matieres.values():
        toutes_notes.extend(notes)
    if len(toutes_notes) >= 2:
        ecart = max(toutes_notes) - min(toutes_notes)
        if ecart >= SEUIL_ECART:
            alertes["ecart_important"].append({
                "etudiant": etudiant,
                "note_min": min(toutes_notes),
                "note_max": max(toutes_notes),
                "ecart": ecart
            })


print("\n")
print("=" * 55)
print("PARTIE 4 : DETECTION D'ANOMALIES")
print("=" * 55)

print("\n[1] Etudiants avec plusieurs notes pour une meme matiere :")
if alertes["notes_multiples"]:
    for a in alertes["notes_multiples"]:
        print(f"  {a['etudiant']} - {a['matiere']} : {a['notes']}")
else:
    print("  Aucune anomalie.")

print("\n[2] Etudiants avec profil incomplet :")
if alertes["profil_incomplet"]:
    for a in alertes["profil_incomplet"]:
        print(f"  {a['etudiant']} - matieres manquantes : {a['matieres_manquantes']}")
else:
    print("  Aucune anomalie.")

print(f"\n[3] Groupes avec moyenne < {SEUIL_GROUPE_FAIBLE} :")
if alertes["groupes_faibles"]:
    for a in alertes["groupes_faibles"]:
        print(f"  {a['groupe']} : moyenne = {a['moyenne']}")
else:
    print("  Aucun groupe faible.")

print(f"\n[4] Etudiants avec ecart important (>= {SEUIL_ECART}) :")
if alertes["ecart_important"]:
    for a in alertes["ecart_important"]:
        print(f"  {a['etudiant']} : min={a['note_min']} max={a['note_max']} ecart={a['ecart']}")
else:
    print("  Aucune anomalie.")