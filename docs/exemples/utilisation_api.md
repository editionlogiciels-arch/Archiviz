# Exemple : Utilisation de l'API programmatique

Cet exemple montre comment utiliser Archiviz programmatiquement via son API Python.

## Installation

```bash
pip install archiviz
```

## Utilisation basique

```python
from archiviz import ModeleGraphe, GestionnaireAnalyse

# Créer le modèle de graphe
modele = ModeleGraphe()

# Créer le gestionnaire d'analyse
analyseur = GestionnaireAnalyse(modele)

# Analyser un répertoire
analyseur.analyser_repertoire("/chemin/vers/projet")

# Obtenir les statistiques
stats = analyseur.obtenir_statistiques()
print(f"Composants : {stats['nombre_noeuds']}")
print(f"Relations : {stats['nombre_aretes']}")
print(f"Langages : {stats['langages_detectes']}")
```

## Utilisation avec assistance IA

```python
from archiviz import ModeleGraphe, GestionnaireAnalyse
from archiviz.assistance_ia import AnalyseurIA

# Créer les composants
modele = ModeleGraphe()
analyseur = GestionnaireAnalyse(modele)
analyseur_ia = AnalyseurIA(modele)

# Analyser le projet
analyseur.analyser_repertoire("/chemin/vers/projet")

# Analyser avec l'IA
resultats_ia = analyseur_ia.analyser_avec_ia(activer=True)

print(f"Bruit réduit : {resultats_ia['bruit_reduit']}")
print(f"Couches détectées : {resultats_ia['couches_detectees']}")
print(f"Motifs détectés : {len(resultats_ia['motifs_detectes'])}")
print(f"Dépendances cycliques : {len(resultats_ia['dependances_cycliques'])}")
print(f"Points de fragilité : {len(resultats_ia['points_fragilite'])}")
```

## Exporter le graphe

```python
from archiviz import ModeleGraphe, GestionnaireAnalyse
import json

# Analyser le projet
modele = ModeleGraphe()
analyseur = GestionnaireAnalyse(modele)
analyseur.analyser_repertoire("/chemin/vers/projet")

# Exporter en JSON
donnees_graphe = modele.vers_dictionnaire()
with open("graphe.json", "w") as f:
    json.dump(donnees_graphe, f, indent=2)
```

## Analyser un fichier spécifique

```python
from archiviz import ModeleGraphe, GestionnaireAnalyse

# Analyser un fichier spécifique
modele = ModeleGraphe()
analyseur = GestionnaireAnalyse(modele)
analyseur.analyser_fichier("/chemin/vers/fichier.py")

# Voir les nœuds créés
for noeud_id, noeud in modele.noeuds.items():
    print(f"{noeud.nom} ({noeud.type_noeud.value})")
```

## Détecter les cycles

```python
from archiviz import ModeleGraphe, GestionnaireAnalyse

# Analyser le projet
modele = ModeleGraphe()
analyseur = GestionnaireAnalyse(modele)
analyseur.analyser_repertoire("/chemin/vers/projet")

# Détecter les cycles
cycles = modele.detecter_cycles()
print(f"Nombre de cycles : {len(cycles)}")

for cycle in cycles:
    print("Cycle détecté :")
    for noeud_id in cycle:
        noeud = modele.obtenir_noeud(noeud_id)
        print(f"  - {noeud.nom}")
```

## Filtrer par type de nœud

```python
from archiviz import ModeleGraphe, GestionnaireAnalyse
from archiviz.graphe.noeud import TypeNoeud

# Analyser le projet
modele = ModeleGraphe()
analyseur = GestionnaireAnalyse(modele)
analyseur.analyser_repertoire("/chemin/vers/projet")

# Obtenir uniquement les classes
classes = modele.obtenir_noeuds_par_type(TypeNoeud.CLASSE)
print(f"Nombre de classes : {len(classes)}")

for classe in classes:
    print(f"  - {classe.nom} dans {classe.chemin}")
```

## Obtenir les relations d'un nœud

```python
from archiviz import ModeleGraphe, GestionnaireAnalyse

# Analyser le projet
modele = ModeleGraphe()
analyseur = GestionnaireAnalyse(modele)
analyseur.analyser_repertoire("/chemin/vers/projet")

# Obtenir un nœud spécifique
noeud = modele.obtenir_noeuds_par_chemin("/chemin/vers/fichier.py")[0]

# Obtenir les arêtes sortantes
aretes_sortantes = modele.obtenir_aretes_sortantes(noeud.identifiant)
print(f"Ce nœud dépend de : {len(aretes_sortantes)} composants")

# Obtenir les arêtes entrantes
aretes_entrantes = modele.obtenir_aretes_entrantes(noeud.identifiant)
print(f"{len(aretes_entrantes)} composants dépendent de ce nœud")
```

## Utilisation avec surveillance

```python
from archiviz import ModeleGraphe, GestionnaireAnalyse
from archiviz.surveillance import ObservateurFichiers
import time

# Analyser le projet
modele = ModeleGraphe()
analyseur = GestionnaireAnalyse(modele)
analyseur.analyser_repertoire("/chemin/vers/projet")

# Créer un callback pour les modifications
def sur_modification(type_evenement, chemin_fichier):
    print(f"Modification {type_evenement} : {chemin_fichier}")
    print(f"Nouveaux composants : {len(modele.noeuds)}")
    print(f"Nouvelles relations : {len(modele.aretes)}")

# Créer l'observateur
observateur = ObservateurFichiers(analyseur, sur_modification)

# Démarrer la surveillance
observateur.demarrer("/chemin/vers/projet")

# Garder le programme en cours
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    observateur.arreter()
```

## Intégration avec FastAPI

```python
from fastapi import FastAPI
from archiviz import ModeleGraphe, GestionnaireAnalyse

app = FastAPI()

# Initialiser Archiviz
modele = ModeleGraphe()
analyseur = GestionnaireAnalyse(modele)
analyseur.analyser_repertoire("/chemin/vers/projet")

@app.get("/api/architecture")
def obtenir_architecture():
    """Retourne l'architecture du projet."""
    return modele.vers_dictionnaire()

@app.get("/api/statistiques")
def obtenir_statistiques():
    """Retourne les statistiques d'analyse."""
    return analyseur.obtenir_statistiques()

@app.get("/api/cycles")
def obtenir_cycles():
    """Retourne les dépendances cycliques."""
    return {"cycles": modele.detecter_cycles()}
```
