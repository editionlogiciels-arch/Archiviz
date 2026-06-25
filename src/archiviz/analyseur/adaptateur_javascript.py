"""
Adaptateur pour l'analyse de code JavaScript/TypeScript.
"""

import re
from typing import Dict, List, Tuple

from archiviz.analyseur.adaptateur_base import AdaptateurBase
from archiviz.graphe.modele_graphe import ModeleGraphe


class AdaptateurJavaScript(AdaptateurBase):
    """Adaptateur pour l'analyse de code JavaScript/TypeScript."""
    
    def __init__(self, modele_graphe: ModeleGraphe):
        """Initialise l'adaptateur JavaScript."""
        super().__init__(modele_graphe)
        self.extensions_fichiers = {".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs"}
        self.langage = "javascript"
    
    def analyser_fichier(self, chemin_fichier: str) -> None:
        """Analyse un fichier JavaScript et met à jour le graphe."""
        try:
            with open(chemin_fichier, "r", encoding="utf-8") as f:
                contenu = f.read()
            
            noeud_fichier = self.creer_noeud_fichier(chemin_fichier)
            self.modele_graphe.ajouter_noeud(noeud_fichier)
            
            imports = self.extraire_imports(contenu)
            for import_nom, ligne in imports:
                noeud_module = self.creer_noeud_module(import_nom, chemin_fichier)
                self.modele_graphe.ajouter_noeud(noeud_module)
                arete = self.creer_arete_import(noeud_fichier.identifiant, noeud_module.identifiant)
                self.modele_graphe.ajouter_arete(arete)
            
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
            
        except Exception:
            pass
    
    def extraire_imports(self, contenu: str) -> List[Tuple[str, int]]:
        """Extrait les imports du contenu JavaScript."""
        imports = []
        lignes = contenu.split("\n")
        
        # Import ES6
        pattern_es6 = r"import\s+.*?from\s+['\"]([^'\"]+)['\"]"
        for i, ligne in enumerate(lignes, 1):
            correspondances = re.findall(pattern_es6, ligne)
            for correspondance in correspondances:
                imports.append((correspondance, i))
        
        # Require CommonJS
        pattern_require = r"require\s*\(\s*['\"]([^'\"]+)['\"]\)"
        for i, ligne in enumerate(lignes, 1):
            correspondances = re.findall(pattern_require, ligne)
            for correspondance in correspondances:
                imports.append((correspondance, i))
        
        return imports
    
    def extraire_classes(self, contenu: str) -> List[Dict]:
        """Extrait les classes du contenu JavaScript."""
        classes = []
        lignes = contenu.split("\n")
        
        pattern_classe = r"class\s+(\w+)"
        for i, ligne in enumerate(lignes, 1):
            correspondances = re.findall(pattern_classe, ligne)
            for correspondance in correspondances:
                classes.append({
                    "nom": correspondance,
                    "ligne_debut": i,
                    "ligne_fin": i
                })
        
        return classes
    
    def extraire_fonctions(self, contenu: str) -> List[Dict]:
        """Extrait les fonctions du contenu JavaScript."""
        fonctions = []
        lignes = contenu.split("\n")
        
        # Fonctions nommées
        pattern_fonction = r"function\s+(\w+)"
        for i, ligne in enumerate(lignes, 1):
            correspondances = re.findall(pattern_fonction, ligne)
            for correspondance in correspondances:
                fonctions.append({
                    "nom": correspondance,
                    "ligne_debut": i,
                    "ligne_fin": i
                })
        
        # Méthodes de classe et fonctions fléchées
        pattern_methode = r"(\w+)\s*\([^)]*\)\s*[{=>]"
        for i, ligne in enumerate(lignes, 1):
            correspondances = re.findall(pattern_methode, ligne)
            for correspondance in correspondances:
                if correspondance not in ["if", "for", "while", "switch", "catch"]:
                    fonctions.append({
                        "nom": correspondance,
                        "ligne_debut": i,
                        "ligne_fin": i
                    })
        
        return fonctions
