"""
Adaptateur pour l'analyse de code Python.
"""

import ast
from typing import Dict, List, Tuple, Set
from pathlib import Path

from archiviz.analyseur.adaptateur_base import AdaptateurBase
from archiviz.graphe.modele_graphe import ModeleGraphe
from archiviz.graphe.noeud import Noeud, TypeNoeud
from archiviz.graphe.arete import Arete, TypeArete


class AdaptateurPython(AdaptateurBase):
    """Adaptateur pour l'analyse de code Python."""
    
    def __init__(self, modele_graphe: ModeleGraphe):
        """Initialise l'adaptateur Python."""
        super().__init__(modele_graphe)
        self.extensions_fichiers = {".py"}
        self.langage = "python"
    
    def analyser_fichier(self, chemin_fichier: str) -> None:
        """Analyse un fichier Python et met à jour le graphe."""
        try:
            with open(chemin_fichier, "r", encoding="utf-8") as f:
                contenu = f.read()
            
            # Créer le nœud de fichier
            noeud_fichier = self.creer_noeud_fichier(chemin_fichier)
            self.modele_graphe.ajouter_noeud(noeud_fichier)
            
            # Parser le code
            arbre = ast.parse(contenu, filename=chemin_fichier)
            
            # Analyser les imports
            imports = self.extraire_imports(contenu)
            for import_nom, ligne in imports:
                noeud_module = self.creer_noeud_module(import_nom, chemin_fichier)
                self.modele_graphe.ajouter_noeud(noeud_module)
                arete = self.creer_arete_import(noeud_fichier.identifiant, noeud_module.identifiant)
                self.modele_graphe.ajouter_arete(arete)
            
            # Analyser les classes
            classes = self.extraire_classes(contenu)
            for classe_info in classes:
                noeud_classe = self.creer_noeud_classe(
                    classe_info["nom"],
                    chemin_fichier,
                    (classe_info["ligne_debut"], classe_info["ligne_fin"])
                )
                self.modele_graphe.ajouter_noeud(noeud_classe)
                arete = self.creer_arete_import(noeud_fichier.identifiant, noeud_classe.identifiant)
                self.modele_graphe.ajouter_arete(arete)
                
                # Héritage
                for base in classe_info.get("bases", []):
                    noeud_base = self.creer_noeud_classe(base, chemin_fichier, (0, 0))
                    self.modele_graphe.ajouter_noeud(noeud_base)
                    arete_heritage = self.creer_arete_heritage(noeud_classe.identifiant, noeud_base.identifiant)
                    self.modele_graphe.ajouter_arete(arete_heritage)
            
            # Analyser les fonctions
            fonctions = self.extraire_fonctions(contenu)
            for fonction_info in fonctions:
                noeud_fonction = self.creer_noeud_fonction(
                    fonction_info["nom"],
                    chemin_fichier,
                    (fonction_info["ligne_debut"], fonction_info["ligne_fin"])
                )
                self.modele_graphe.ajouter_noeud(noeud_fonction)
                arete = self.creer_arete_import(noeud_fichier.identifiant, noeud_fonction.identifiant)
                self.modele_graphe.ajouter_arete(arete)
            
        except SyntaxError:
            # Ignorer les fichiers avec des erreurs de syntaxe
            pass
        except Exception:
            # Ignorer les autres erreurs
            pass
    
    def extraire_imports(self, contenu: str) -> List[Tuple[str, int]]:
        """Extrait les imports du contenu Python."""
        imports = []
        try:
            arbre = ast.parse(contenu)
            for noeud in ast.walk(arbre):
                if isinstance(noeud, ast.Import):
                    for alias in noeud.names:
                        imports.append((alias.name, noeud.lineno))
                elif isinstance(noeud, ast.ImportFrom):
                    module = noeud.module or ""
                    for alias in noeud.names:
                        nom_complet = f"{module}.{alias.name}" if module else alias.name
                        imports.append((nom_complet, noeud.lineno))
        except SyntaxError:
            pass
        return imports
    
    def extraire_classes(self, contenu: str) -> List[Dict]:
        """Extrait les classes du contenu Python."""
        classes = []
        try:
            arbre = ast.parse(contenu)
            for noeud in ast.walk(arbre):
                if isinstance(noeud, ast.ClassDef):
                    bases = []
                    for base in noeud.bases:
                        if isinstance(base, ast.Name):
                            bases.append(base.id)
                        elif isinstance(base, ast.Attribute):
                            bases.append(ast.unparse(base))
                    
                    classes.append({
                        "nom": noeud.name,
                        "ligne_debut": noeud.lineno,
                        "ligne_fin": noeud.end_lineno if noeud.end_lineno else noeud.lineno,
                        "bases": bases
                    })
        except SyntaxError:
            pass
        return classes
    
    def extraire_fonctions(self, contenu: str) -> List[Dict]:
        """Extrait les fonctions du contenu Python."""
        fonctions = []
        try:
            arbre = ast.parse(contenu)
            for noeud in ast.walk(arbre):
                if isinstance(noeud, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    fonctions.append({
                        "nom": noeud.name,
                        "ligne_debut": noeud.lineno,
                        "ligne_fin": noeud.end_lineno if noeud.end_lineno else noeud.lineno
                    })
        except SyntaxError:
            pass
        return fonctions
