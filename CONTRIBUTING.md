# Guide de Contribution

Merci de votre intérêt pour contribuer à Archiviz ! Ce guide vous aidera à démarrer.

## Table des matières

- [Code de conduite](#code-de-conduite)
- [Comment contribuer](#comment-contribuer)
- [Configuration du développement](#configuration-du-développement)
- [Structure du projet](#structure-du-projet)
- [Tests](#tests)
- [Style de code](#style-de-code)
- [Soumission de pull requests](#soumission-de-pull-requests)

## Code de conduite

- Soyez respectueux et inclusif
- Acceptez les critiques constructives
- Concentrez-vous sur ce qui est le mieux pour la communauté
- Montrez de l'empathie envers les autres contributeurs

## Comment contribuer

### Signaler des bugs

Ouvrez une issue sur GitHub avec :
- Un titre descriptif
- La description du bug
- Les étapes pour reproduire
- Le comportement attendu
- L'environnement (OS, version Python)
- Des captures d'écran si applicable

### Proposer des fonctionnalités

Ouvrez une issue pour discuter de la fonctionnalité avant de commencer le développement. Incluez :
- La description de la fonctionnalité
- Le cas d'usage
- Les alternatives considérées
- Les implications techniques

### Soumettre du code

1. Fork le dépôt
2. Créez une branche pour votre fonctionnalité (`git checkout -b feature/ma-fonctionnalite`)
3. Commitez vos changements (`git commit -am 'Ajouter ma fonctionnalité'`)
4. Pushez vers la branche (`git push origin feature/ma-fonctionnalite`)
5. Ouvrez une Pull Request

## Configuration du développement

### Prérequis

- Python 3.9 ou supérieur
- pip
- Git

### Installation

```bash
# Cloner le dépôt
git clone https://github.com/archiviz/archiviz.git
cd archiviz

# Créer un environnement virtuel
python -m venv venv
source venv/bin/activate  # Sur Windows: venv\Scripts\activate

# Installer en mode développement
pip install -e ".[dev]"
```

### Exécution des tests

```bash
# Lancer tous les tests
pytest

# Lancer avec couverture
pytest --cov=archiviz --cov-report=html

# Lancer un fichier de tests spécifique
pytest tests/test_modele_graphe.py
```

### Linter et formattage

```bash
# Linter avec ruff
ruff check src/

# Formater avec black
black src/

# Vérifier les types avec mypy
mypy src/
```

## Structure du projet

```
archiviz/
├── src/archiviz/
│   ├── analyseur/          # Adaptateurs d'analyse par langage
│   ├── graphe/             # Modèle de graphe
│   ├── surveillance/       # Surveillance du système de fichiers
│   ├── serveur/            # Serveur FastAPI
│   ├── interface_web/      # Interface HTML/JS
│   ├── assistance_ia/      # Analyse IA
│   └── interface_ligne_commande.py  # CLI
├── tests/                  # Tests unitaires
├── docs/                   # Documentation
└── pyproject.toml         # Configuration du package
```

## Tests

### Écrire des tests

Les tests doivent être écrits dans le dossier `tests/` avec le préfixe `test_`.

```python
# tests/test_mon_module.py
import pytest
from archiviz.mon_module import MaClasse

def test_ma_fonctionnalite():
    objet = MaClasse()
    resultat = objet.ma_methode()
    assert resultat == attendu
```

### Couverture de tests

Visez une couverture de tests d'au moins 80% pour le nouveau code.

## Style de code

### Python

- Suivez PEP 8
- Utilisez Black pour le formattage
- Utilisez Ruff pour le linting
- Ajoutez des docstrings aux fonctions et classes publiques
- Utilisez des noms descriptifs en français

### Exemple

```python
def ma_fonction(parametre1: str, parametre2: int) -> bool:
    """
    Description brève de la fonction.
    
    Args:
        parametre1: Description du paramètre 1
        parametre2: Description du paramètre 2
    
    Returns:
        Description de la valeur de retour
    """
    # Implémentation
    return True
```

## Soumission de pull requests

### Checklist avant de soumettre

- [ ] Les tests passent
- [ ] Le code est formatté avec Black
- [ ] Le code passe Ruff
- [ ] Les types sont vérifiés avec mypy
- [ ] La documentation est mise à jour
- [ ] Les commits sont clairs et descriptifs
- [ ] La branche est à jour avec main

### Message de commit

Utilisez des messages de commit clairs :

```
Ajouter: support pour le langage Ruby
Corriger: erreur lors de l'analyse des imports cycliques
Améliorer: performance de l'analyse des grands projets
Documentation: mettre à jour le guide d'installation
```

### Description de la Pull Request

Incluez dans la description :
- Le but de la PR
- Les changements effectués
- Les tests ajoutés
- Les breaking changes (si applicable)
- Screenshots pour les changements UI

## Ajout d'un nouveau langage

Pour ajouter le support d'un nouveau langage :

1. Créer un adaptateur dans `src/archiviz/analyseur/adaptateur_nouveau_langage.py`
2. Hériter de `AdaptateurBase`
3. Implémenter les méthodes requises :
   - `analyser_fichier()`
   - `extraire_imports()`
   - `extraire_classes()`
   - `extraire_fonctions()`
4. Ajouter l'extension de fichier à `extensions_fichiers`
5. Enregistrer l'adaptateur dans `GestionnaireAnalyse._initialiser_adaptateurs()`
6. Ajouter des tests dans `tests/test_analyseur.py`
7. Ajouter la documentation dans `docs/langages/nouveau_langage.md`

## Questions ?

N'hésitez pas à ouvrir une issue pour toute question ou suggestion.
