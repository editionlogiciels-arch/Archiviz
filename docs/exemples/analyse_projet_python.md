# Exemple : Analyse d'un projet Python

Cet exemple montre comment analyser un projet Python avec Archiviz.

## Structure du projet

```
mon_projet_python/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── user.py
│   ├── services/
│   │   ├── __init__.py
│   │   └── user_service.py
│   └── repositories/
│       ├── __init__.py
│       └── user_repository.py
├── tests/
│   └── test_user.py
├── requirements.txt
└── README.md
```

## Lancer l'analyse

```bash
# Naviguer vers le répertoire du projet
cd mon_projet_python

# Lancer Archiviz
archiviz start
```

Archiviz analysera automatiquement :
- Tous les fichiers `.py`
- Les imports entre modules
- Les classes et leurs méthodes
- Les relations entre services, repositories et models

## Résultats attendus

### Statistiques
- **Composants** : ~15 (fichiers, modules, classes, fonctions)
- **Relations** : ~20 (imports, appels de méthodes)
- **Langages** : Python

### Couches détectées
- **Présentation** : `main.py`
- **Application** : `user_service.py`
- **Domaine** : `user.py`
- **Persistance** : `user_repository.py`

### Relations détectées
- `main.py` importe `UserService`
- `UserService` importe `UserRepository` et `User`
- `UserRepository` utilise `User`

## Avec assistance IA

```bash
archiviz start --ia
```

L'IA détectera :
- Les dépendances standard masquées (`os`, `sys`, etc.)
- Le pattern architectural (probablement MVC ou en couches)
- Les éventuels cycles de dépendances
- Les points de fragilité

## Filtres dans l'interface web

Une fois l'interface ouverte (http://localhost:8000), vous pouvez :

1. **Filtrer par type** : Afficher uniquement les classes
2. **Filtrer par langage** : Afficher uniquement Python
3. **Rechercher** : Chercher "UserService" pour trouver rapidement ce composant
4. **Voir les détails** : Cliquer sur un nœud pour voir ses détails

## Exemple de code analysé

```python
# app/models/user.py
from dataclasses import dataclass
from datetime import datetime

@dataclass
class User:
    id: int
    name: str
    email: str
    created_at: datetime

# app/repositories/user_repository.py
from typing import List, Optional
from app.models.user import User

class UserRepository:
    def find_all(self) -> List[User]:
        # Implémentation
        pass
    
    def find_by_id(self, user_id: int) -> Optional[User]:
        # Implémentation
        pass
    
    def save(self, user: User) -> User:
        # Implémentation
        pass

# app/services/user_service.py
from typing import List
from app.models.user import User
from app.repositories.user_repository import UserRepository

class UserService:
    def __init__(self, repository: UserRepository):
        self.repository = repository
    
    def get_all_users(self) -> List[User]:
        return self.repository.find_all()
    
    def create_user(self, name: str, email: str) -> User:
        user = User(id=0, name=name, email=email, created_at=datetime.now())
        return self.repository.save(user)

# app/main.py
from app.services.user_service import UserService
from app.repositories.user_repository import UserRepository

def main():
    repository = UserRepository()
    service = UserService(repository)
    users = service.get_all_users()
    print(f"Nombre d'utilisateurs : {len(users)}")

if __name__ == "__main__":
    main()
```

## Visualisation

Dans l'interface web, vous verrez :
- Un graphe avec les nœuds représentant les composants
- Des arêtes représentant les imports et dépendances
- Une coloration par type de composant (classes en orange, fonctions en violet, etc.)
- La possibilité de zoomer et de naviguer dans le graphe
