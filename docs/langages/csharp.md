# Analyse C# avec Archiviz

Archiviz analyse les projets C# en extrayant les classes, interfaces, méthodes et leurs relations.

## Composants détectés

### Fichiers
- `.cs` - Fichiers source C#

### Namespaces
- Déclarations de namespace (`namespace MonProjet.Services`)
- Imports (`using System;`)
- Imports avec alias (`using MonAlias = System.Collections.Generic;`)

### Classes
- Classes standards (`public class MaClasse {}`)
- Classes abstraites (`public abstract class ClasseAbstraite {}`)
- Classes statiques (`public static class ClasseStatique {}`)
- Classes avec héritage (`class SousClasse : Parent {}`)

### Interfaces
- Définitions d'interface (`public interface IMonInterface {}`)
- Implémentations multiples (`class Classe : IInterface1, IInterface2 {}`)

### Méthodes
- Méthodes d'instance
- Méthodes statiques
- Méthodes abstraites
- Méthodes virtuelles
- Constructeurs
- Propriétés

## Relations détectées

- **Imports** : Relations entre namespaces et types importés
- **Héritage** : Relations entre classes parentes et enfants
- **Implémentation** : Relations entre interfaces et classes
- **Appels de méthodes** : Relations entre méthodes appelantes et appelées
- **Utilisation de types** : Relations via les types de paramètres et retours

## Exemple

```csharp
// fichier: Services/UserService.cs
using MonProjet.Models;
using MonProjet.Repositories;
using System.Collections.Generic;

namespace MonProjet.Services
{
    public class UserService
    {
        private readonly UserRepository _repository;
        
        public UserService(UserRepository repository)
        {
            _repository = repository;
        }
        
        public List<User> GetAllUsers()
        {
            return _repository.FindAll();
        }
        
        public User CreateUser(string name)
        {
            var user = new User { Name = name };
            return _repository.Save(user);
        }
    }
}
```

Archiviz détectera :
- Le namespace `MonProjet.Services`
- Les imports vers `User`, `UserRepository`, `List`
- La classe `UserService` avec ses méthodes
- Les relations entre ces composants

## Patterns architecturaux détectés

### MVC (Model-View-Controller)
- Controllers (classes dans `Controllers`)
- Models (classes dans `Models`)
- Views (Razor, Blazor)

### ASP.NET Core
- Controllers (`[ApiController]`)
- Services (injection de dépendances)
- Repositories
- Middlewares

### Clean Architecture
- Domain (entities)
- Application (services, use cases)
- Infrastructure (repositories, data)
- Presentation (API, UI)

## Limitations

- Les attributs complexes ne sont pas analysés en détail
- Le code généré (source generators) est partiellement analysé
- Les réflexions dynamiques ne sont pas analysées
- Les fichiers de configuration (.csproj) ne sont pas analysés

## Bonnes pratiques pour une meilleure analyse

1. **Organiser en namespaces logiques** : Facilite la détection des couches
2. **Utiliser des interfaces** : Meilleure abstraction des relations
3. **Préférer l'injection de dépendances** : Meilleure visibilité
4. **Documenter les classes** : Les XML docs sont préservés
