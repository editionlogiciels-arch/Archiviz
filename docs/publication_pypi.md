# Guide de Publication sur PyPI

Ce guide explique comment publier le package Archiviz sur PyPI.

## Prérequis

- Compte PyPI : https://pypi.org/account/register/
- Python 3.9 ou supérieur
- pip
- twine (outil de publication)
- Clé API PyPI (optionnel mais recommandé)

## Configuration initiale

### 1. Installer les outils de publication

```bash
pip install build twine
```

### 2. Créer un compte PyPI

1. Allez sur https://pypi.org/account/register/
2. Créez un compte avec votre email
3. Vérifiez votre email
4. Activez l'authentification à deux facteurs (2FA) recommandée

### 3. Configurer l'authentification API

**Option A : Token API (recommandé)**

1. Connectez-vous à PyPI
2. Allez dans Account settings → API tokens
3. Créez un nouveau token avec le scope "Entire account"
4. Sauvegardez le token (il ne sera affiché qu'une seule fois)

Configurez twine avec le token :

```bash
# Créer le fichier ~/.pypirc
twine config
```

Ou utilisez la variable d'environnement :

```bash
# Windows
set TWINE_USERNAME=__token__
set TWINE_PASSWORD=votre_token_ici

# Linux/Mac
export TWINE_USERNAME=__token__
export TWINE_PASSWORD=votre_token_ici
```

**Option B : Nom d'utilisateur et mot de passe**

```bash
# Créer le fichier ~/.pypirc
[pypi]
username = votre_nom_utilisateur
password = votre_mot_de_passe
```

## Préparation du package

### 1. Vérifier la version

Ouvrez `pyproject.toml` et vérifiez la version :

```toml
[project]
name = "archiviz"
version = "0.1.0"  # Mettez à jour si nécessaire
```

### 2. Mettre à jour le CHANGELOG

Ajoutez les changements de cette version dans `CHANGELOG.md`.

### 3. Vérifier les tests

```bash
# Lancer les tests
pytest

# Avec couverture
pytest --cov=archiviz --cov-report=html
```

### 4. Vérifier le linting

```bash
# Linter
ruff check src/

# Formattage
black src/

# Types
mypy src/
```

### 5. Construire le package

```bash
# Nettoyer les anciens builds
rm -rf dist/ build/ *.egg-info

# Construire le package
python -m build
```

Cela créera deux fichiers dans le dossier `dist/` :
- `archiviz-0.1.0-py3-none-any.whl` (wheel)
- `archiviz-0.1.0.tar.gz` (source)

### 6. Vérifier le package

```bash
twine check dist/*
```

Cela vérifie que le package est valide pour PyPI.

### 7. Tester localement (optionnel)

```bash
# Créer un environnement virtuel de test
python -m venv test_env
source test_env/bin/activate  # Sur Windows: test_env\Scripts\activate

# Installer depuis le wheel local
pip install dist/archiviz-0.1.0-py3-none-any.whl

# Tester
archiviz --help
archiviz version

# Désinstaller
pip uninstall archiviz
deactivate
```

## Publication sur TestPyPI (recommandé)

TestPyPI est une instance de test de PyPI pour vérifier que tout fonctionne.

### 1. Créer un compte TestPyPI

https://test.pypi.org/account/register/

### 2. Configurer TestPyPI

Ajoutez ceci à votre `~/.pypirc` :

```ini
[testpypi]
username = __token__
password = votre_token_testpypi
```

### 3. Publier sur TestPyPI

```bash
twine upload --repository testpypi dist/*
```

### 4. Tester depuis TestPyPI

```bash
# Installer depuis TestPyPI
pip install --index-url https://test.pypi.org/simple/ archiviz

# Tester
archiviz --help
```

## Publication sur PyPI

Une fois que tout fonctionne sur TestPyPI, publiez sur PyPI.

### 1. Publier

```bash
twine upload dist/*
```

### 2. Vérifier

Allez sur https://pypi.org/project/archiviz/ pour vérifier que le package est bien publié.

### 3. Installer depuis PyPI

```bash
pip install archiviz
```

## Gestion des versions

Pour publier une nouvelle version :

1. Mettez à jour la version dans `pyproject.toml`
2. Ajoutez les changements dans `CHANGELOG.md`
3. Suivez les étapes de préparation et publication
4. PyPI n'accepte pas les réuploads de la même version

## Déploiement automatisé avec GitHub Actions

Vous pouvez automatiser la publication avec GitHub Actions.

### 1. Créer un secret GitHub

- Allez dans Settings → Secrets and variables → Actions
- Ajoutez un secret `PYPI_API_TOKEN` avec votre token PyPI

### 2. Créer le workflow

Créez `.github/workflows/publish.yml` :

```yaml
name: Publish to PyPI

on:
  push:
    tags:
      - 'v*'

jobs:
  publish:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.9'
      
      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install build twine
      
      - name: Build package
        run: python -m build
      
      - name: Publish to PyPI
        env:
          TWINE_USERNAME: __token__
          TWINE_PASSWORD: ${{ secrets.PYPI_API_TOKEN }}
        run: twine upload dist/*
```

### 3. Publier avec un tag

```bash
git tag v0.1.0
git push origin v0.1.0
```

Le workflow se lancera automatiquement et publiera sur PyPI.

## Dépannage

### Erreur : "File already exists"

PyPI n'accepte pas les réuploads. Incrémentez la version dans `pyproject.toml`.

### Erreur : "403 Forbidden"

Vérifiez que votre token API a les bons droits et n'est pas expiré.

### Erreur : "Invalid or missing authentication credentials"

Vérifiez votre configuration `~/.pypirc` ou vos variables d'environnement.

### Erreur : "HTTPError 400 Bad Request"

Le package a probablement des problèmes de métadonnées. Vérifiez avec `twine check dist/*`.

## Bonnes pratiques

1. **Toujours tester sur TestPyPI d'abord**
2. **Incrémenter la version à chaque publication**
3. **Documenter les changements dans CHANGELOG.md**
4. **Utiliser des tags Git pour les versions**
5. **Automatiser avec GitHub Actions**
6. **Vérifier les tests avant publication**
7. **Utiliser des tokens API plutôt que les mots de passe**

## Ressources

- Documentation PyPI : https://packaging.python.org/tutorials/packaging-projects/
- Guide Twine : https://twine.readthedocs.io/
- TestPyPI : https://test.pypi.org/
