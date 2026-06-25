"""
Classe de base pour les adaptateurs d'analyse de code source.
"""

from abc import ABC, abstractmethod
from typing import Dict, List, Optional, Set, Tuple
from pathlib import Path
import ast

from archiviz.graphe.modele_graphe import ModeleGraphe
from archiviz.graphe.noeud import Noeud, TypeNoeud
from archiviz.graphe.arete import Arete, TypeArete
from archiviz.utils.gestionnaire_erreurs import GestionnaireErreurs


class AdaptateurBase(ABC):
    """Classe de base abstraite pour les adaptateurs d'analyse."""
    
    def __init__(self, modele_graphe: ModeleGraphe):
        """Initialise l'adaptateur avec le modèle de graphe."""
        self.modele_graphe = modele_graphe
        self.extensions_fichiers: Set[str] = set()
        self.langage: Optional[str] = None
        self.gestionnaire_erreurs = GestionnaireErreurs()
    
    @abstractmethod
    def analyser_fichier(self, chemin_fichier: str) -> None:
        """Analyse un fichier et met à jour le graphe."""
        pass
    
    @abstractmethod
    def extraire_imports(self, contenu: str) -> List[Tuple[str, int]]:
        """Extrait les imports du contenu du fichier."""
        pass
    
    @abstractmethod
    def extraire_classes(self, contenu: str) -> List[Dict]:
        """Extrait les classes du contenu du fichier."""
        pass
    
    @abstractmethod
    def extraire_fonctions(self, contenu: str) -> List[Dict]:
        """Extrait les fonctions du contenu du fichier."""
        pass
    
    def peut_analyser(self, chemin_fichier: str) -> bool:
        """Vérifie si l'adaptateur peut analyser ce fichier."""
        extension = Path(chemin_fichier).suffix.lower()
        return extension in self.extensions_fichiers
    
    def creer_noeud_fichier(self, chemin_fichier: str) -> Noeud:
        """Crée un nœud de fichier."""
        try:
            chemin = Path(chemin_fichier)
            identifiant = self.modele_graphe.generer_identifiant_noeud(
                str(chemin), chemin.name, TypeNoeud.FICHIER
            )
            
            return Noeud(
                identifiant=identifiant,
                type_noeud=TypeNoeud.FICHIER,
                nom=chemin.name,
                chemin=str(chemin.parent),
                langage=self.langage
            )
        except Exception as e:
            self.gestionnaire_erreurs.log_erreur(f"Erreur création nœud fichier {chemin_fichier}", e)
            return None
    
    def creer_noeud_module(self, nom_module: str, chemin: str) -> Noeud:
        """Crée un nœud de module."""
        try:
            identifiant = self.modele_graphe.generer_identifiant_noeud(
                chemin, nom_module, TypeNoeud.MODULE
            )
            
            return Noeud(
                identifiant=identifiant,
                type_noeud=TypeNoeud.MODULE,
                nom=nom_module,
                chemin=chemin,
                langage=self.langage
            )
        except Exception as e:
            self.gestionnaire_erreurs.log_erreur(f"Erreur création nœud module {nom_module}", e)
            return None
    
    def creer_noeud_classe(self, nom_classe: str, chemin_fichier: str, 
                          lignes: Tuple[int, int]) -> Noeud:
        """Crée un nœud de classe."""
        try:
            identifiant = self.modele_graphe.generer_identifiant_noeud(
                chemin_fichier, nom_classe, TypeNoeud.CLASSE
            )
            
            return Noeud(
                identifiant=identifiant,
                type_noeud=TypeNoeud.CLASSE,
                nom=nom_classe,
                chemin=chemin_fichier,
                langage=self.langage,
                lignes_debut=lignes[0],
                lignes_fin=lignes[1]
            )
        except Exception as e:
            self.gestionnaire_erreurs.log_erreur(f"Erreur création nœud classe {nom_classe}", e)
            return None
    
    def creer_noeud_fonction(self, nom_fonction: str, chemin_fichier: str,
                            lignes: Tuple[int, int]) -> Noeud:
        """Crée un nœud de fonction."""
        try:
            identifiant = self.modele_graphe.generer_identifiant_noeud(
                chemin_fichier, nom_fonction, TypeNoeud.FONCTION
            )
            
            return Noeud(
                identifiant=identifiant,
                type_noeud=TypeNoeud.FONCTION,
                nom=nom_fonction,
                chemin=chemin_fichier,
                langage=self.langage,
                lignes_debut=lignes[0],
                lignes_fin=lignes[1]
            )
        except Exception as e:
            self.gestionnaire_erreurs.log_erreur(f"Erreur création nœud fonction {nom_fonction}", e)
            return None
    
    def creer_arete_import(self, source: str, cible: str) -> Arete:
        """Crée une arête d'import."""
        try:
            identifiant = self.modele_graphe.generer_identifiant_arete(
                source, cible, TypeArete.IMPORT
            )
            
            return Arete(
                identifiant=identifiant,
                source=source,
                cible=cible,
                type_arete=TypeArete.IMPORT
            )
        except Exception as e:
            self.gestionnaire_erreurs.log_erreur(f"Erreur création arête import {source}->{cible}", e)
            return None
    
    def creer_arete_appel(self, source: str, cible: str) -> Arete:
        """Crée une arête d'appel de fonction."""
        try:
            identifiant = self.modele_graphe.generer_identifiant_arete(
                source, cible, TypeArete.APPEL_FONCTION
            )
            
            return Arete(
                identifiant=identifiant,
                source=source,
                cible=cible,
                type_arete=TypeArete.APPEL_FONCTION
            )
        except Exception as e:
            self.gestionnaire_erreurs.log_erreur(f"Erreur création arête appel {source}->{cible}", e)
            return None
    
    def creer_arete_heritage(self, source: str, cible: str) -> Arete:
        """Crée une arête d'héritage."""
        try:
            identifiant = self.modele_graphe.generer_identifiant_arete(
                source, cible, TypeArete.HERITAGE
            )
            
            return Arete(
                identifiant=identifiant,
                source=source,
                cible=cible,
                type_arete=TypeArete.HERITAGE
            )
        except Exception as e:
            self.gestionnaire_erreurs.log_erreur(f"Erreur création arête héritage {source}->{cible}", e)
            return None
