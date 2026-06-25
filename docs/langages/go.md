# Analyse Go avec Archiviz

Archiviz analyse les projets Go en extrayant les packages, structures, fonctions et leurs relations.

## Composants détectés

### Fichiers
- `.go` - Fichiers source Go

### Packages
- Déclarations de package (`package main`)
- Imports de packages (`import "fmt"`)
- Imports avec alias (`import f "fmt"`)
- Imports groupés

### Structures
- Définitions de struct (`type User struct {}`)
- Structures avec champs
- Structures embarquées (composition)
- Interfaces

### Fonctions
- Fonctions standards (`func maFonction() {}`)
- Méthodes de structures (`func (u *User) Nom() string {}`)
- Fonctions anonymes
- Fonctions variadiques

## Relations détectées

- **Imports** : Relations entre packages importés
- **Composition** : Relations via les structures embarquées
- **Appels de fonctions** : Relations entre fonctions appelantes et appelées
- **Implémentation d'interfaces** : Relations implicites

## Exemple

```go
// fichier: services/user_service.go
package services

import (
    "models"
    "repositories"
)

type UserService struct {
    repository *repositories.UserRepository
}

func NewUserService(repo *repositories.UserRepository) *UserService {
    return &UserService{repository: repo}
}

func (s *UserService) GetAllUsers() []models.User {
    return s.repository.FindAll()
}

func (s *UserService) CreateUser(name string) models.User {
    user := models.User{Name: name}
    return s.repository.Save(user)
}
```

Archiviz détectera :
- Le package `services`
- Les imports vers `models`, `repositories`
- La structure `UserService` avec ses méthodes
- Les relations entre ces composants

## Patterns architecturaux détectés

### Clean Architecture
- Domain (entities)
- Use cases (services)
- Interfaces (repositories)
- Infrastructure (implementations)

### Microservices
- Services indépendants
- Communication via gRPC/HTTP
- Isolation des packages

### Standard Go Project Layout
- `cmd/` - Applications
- `internal/` - Code privé
- `pkg/` - Code public
- `api/` - Définitions API

## Limitations

- Les goroutines ne sont pas analysées en détail
- Les channels sont analysés comme des types standards
- Le code généré (`go generate`) est partiellement analysé
- Les fichiers de configuration (`go.mod`) ne sont pas analysés

## Bonnes pratiques pour une meilleure analyse

1. **Organiser en packages cohérents** : Facilite la visualisation
2. **Utiliser des interfaces** : Meilleure abstraction des relations
3. **Éviter les imports cycliques** : Archiviz les détectera
4. **Documenter les packages** : Les commentaires sont préservés
