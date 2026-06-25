# Analyse Python avec Archiviz

Archiviz analyse les projets Python en extrayant automatiquement les imports, classes, fonctions et leurs relations.

## Composants détectés

### Fichiers
- Tous les fichiers `.py` sont analysés
- Les fichiers de configuration (`setup.py`, `pyproject.toml`) sont inclus

### Modules
- Imports standards (`import os`, `import sys`)
- Imports relatifs (`from . import module`)
- Imports de paquets (`from package import module`)

### Classes
- Définitions de classes (`class MaClasse:`)
- Classes avec héritage (`class SousClasse(Parent):`)
- Méthodes de classe et d'instance

### Fonctions
- Fonctions standards (`def ma_fonction():`)
- Fonctions asynchrones (`async def async_fonction():`)
- Méthodes de classes
- Fonctions lambda (limité)

## Relations détectées

- **Imports** : Relation entre fichiers/modules importés
- **Héritage** : Relation entre classes parentes et enfants
- **Appels de fonctions** : Relation entre fonctions appelantes et appelées
- **Instanciation** : Relation lors de la création d'objets

## Exemple

```python
# fichier: services/user_service.py
import os
from typing import List
from models.user import User
from repositories.user_repository import UserRepository

class UserService:
    def __init__(self, repository: UserRepository):
        self.repository = repository
    
    def recuperation_utilisateurs(self) -> List[User]:
        return self.repository.find_all()
    
    def creationuutilisateurs(self, name: str) -> User:
        user = User(name=name)
        return self.repository.save(user)
```

Archiviz détectera :
- Le module `UserService`
- Les imports vers `os`, `typing`, `User`, `UserRepository`
- La classe `UserService` avec ses méthodes
- Les relations entre ces composants

## Limitations

- Les décorateurs complexes ne sont pas analysés en détail
- Les métaclasses sont analysées comme des classes standard
- Le code exécuté dynamiquement (`eval`, `exec`) n'est pas analysé

## Bonnes pratiques pour une meilleure analyse

1. **Utiliser des imports explicites** : Préférez `from module import fonction` à `import module`
2. **Éviter les imports circulaires** : Archiviz les détectera comme des cycles
3. **Organiser en modules cohérents** : Facilite la visualisation des couches
4. **Documenter les classes** : Les docstrings sont préservés dans les métadonnées
