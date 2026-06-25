"""
Adaptateur pour l'analyse de code C#.
"""

import re
from typing import Dict, List, Tuple

from archiviz.analyseur.adaptateur_base import AdaptateurBase
from archiviz.graphe.modele_graphe import ModeleGraphe


class AdaptateurCSharp(AdaptateurBase):
    """Adaptateur pour l'analyse de code C#."""
    
    def __init__(self, modele_graphe: ModeleGraphe):
        """Initialise l'adaptateur C#."""
        super().__init__(modele_graphe)
        self.extensions_fichiers = {".cs"}
        self.langage = "csharp"
    
    def analyser_fichier(self, chemin_fichier: str) -> None:
        """Analyse un fichier C# et met à jour le graphe."""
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
        """Extrait les imports du contenu C#."""
        imports = []
        lignes = contenu.split("\n")
        
        pattern_using = r"using\s+([\w.]+);"
        for i, ligne in enumerate(lignes, 1):
            correspondances = re.findall(pattern_using, ligne)
            for correspondance in correspondances:
                imports.append((correspondance, i))
        
        return imports
    
    def extraire_classes(self, contenu: str) -> List[Dict]:
        """Extrait les classes du contenu C#."""
        classes = []
        lignes = contenu.split("\n")
        
        pattern_classe = r"(?:public|private|protected|internal)?\s*(?:abstract\s+)?(?:sealed\s+)?(?:static\s+)?class\s+(\w+)"
        for i, ligne in enumerate(lignes, 1):
            correspondances = re.findall(pattern_classe, ligne)
            for correspondance in correspondances:
                classes.append({
                    "nom": correspondance,
                    "ligne_debut": i,
                    "ligne_fin": i
                })
        
        pattern_interface = r"(?:public|private|protected|internal)?\s*interface\s+(\w+)"
        for i, ligne in enumerate(lignes, 1):
            correspondances = re.findall(pattern_interface, ligne)
            for correspondance in correspondances:
                classes.append({
                    "nom": correspondance,
                    "ligne_debut": i,
                    "ligne_fin": i
                })
        
        return classes
    
    def extraire_fonctions(self, contenu: str) -> List[Dict]:
        """Extrait les fonctions du contenu C#."""
        fonctions = []
        lignes = contenu.split("\n")
        
        pattern_methode = r"(?:public|private|protected|internal)?\s*(?:static\s+)?(?:virtual\s+)?(?:override\s+)?(?:async\s+)?\w+\s+(\w+)\s*\([^)]*\)"
        for i, ligne in enumerate(lignes, 1):
            correspondances = re.findall(pattern_methode, ligne)
            for correspondance in correspondances:
                if correspondance not in ["if", "for", "while", "switch", "catch", "class", "interface"]:
                    fonctions.append({
                        "nom": correspondance,
                        "ligne_debut": i,
                        "ligne_fin": i
                    })
        
        return fonctions
