"""
Représentation d'un nœud dans le graphe d'architecture.
"""

from enum import Enum
from typing import Dict, List, Optional, Set, Any
from dataclasses import dataclass, field
from datetime import datetime


class TypeNoeud(Enum):
    """Types de nœuds possibles dans le graphe."""
    DOSSIER = "dossier"
    FICHIER = "fichier"
    MODULE = "module"
    CLASSE = "classe"
    FONCTION = "fonction"
    METHODE = "methode"
    VARIABLE = "variable"
    INTERFACE = "interface"
    TABLE_BASE_DONNEES = "table_base_donnees"
    SERVICE = "service"
    CONTENEUR = "conteneur"
    POINT_TERMINAL_API = "point_terminal_api"
    COMPOSANT = "composant"


class CoucheArchitecture(Enum):
    """Couches architecturales détectées."""
    PRESENTATION = "presentation"
    APPLICATION = "application"
    DOMAINE = "domaine"
    INFRASTRUCTURE = "infrastructure"
    PERSISTANCE = "persistance"
    EXTERNE = "externe"
    INCONNU = "inconnu"


@dataclass
class Noeud:
    """Représente un composant dans l'architecture du projet."""
    
    identifiant: str
    type_noeud: TypeNoeud
    nom: str
    chemin: str
    langage: Optional[str] = None
    couche: Optional[CoucheArchitecture] = None
    metadonnees: Dict = field(default_factory=dict)
    etiquettes: Set[str] = field(default_factory=set)
    lignes_debut: Optional[int] = None
    lignes_fin: Optional[int] = None
    date_creation: datetime = field(default_factory=datetime.now)
    date_modification: datetime = field(default_factory=datetime.now)
    visible: bool = True
    analyse_par_ia: bool = False
    
    def vers_dictionnaire(self) -> Dict:
        """Convertit le nœud en dictionnaire pour la sérialisation."""
        return {
            "identifiant": self.identifiant,
            "type_noeud": self.type_noeud.value,
            "nom": self.nom,
            "chemin": self.chemin,
            "langage": self.langage,
            "couche": self.couche.value if self.couche else None,
            "metadonnees": self.metadonnees,
            "etiquettes": list(self.etiquettes),
            "lignes_debut": self.lignes_debut,
            "lignes_fin": self.lignes_fin,
            "date_creation": self.date_creation.isoformat(),
            "date_modification": self.date_modification.isoformat(),
            "visible": self.visible,
            "analyse_par_ia": self.analyse_par_ia
        }
    
    @classmethod
    def depuis_dictionnaire(cls, donnees: Dict) -> "Noeud":
        """Crée un nœud depuis un dictionnaire."""
        return cls(
            identifiant=donnees["identifiant"],
            type_noeud=TypeNoeud(donnees["type_noeud"]),
            nom=donnees["nom"],
            chemin=donnees["chemin"],
            langage=donnees.get("langage"),
            couche=CoucheArchitecture(donnees["couche"]) if donnees.get("couche") else None,
            metadonnees=donnees.get("metadonnees", {}),
            etiquettes=set(donnees.get("etiquettes", [])),
            lignes_debut=donnees.get("lignes_debut"),
            lignes_fin=donnees.get("lignes_fin"),
            date_creation=datetime.fromisoformat(donnees["date_creation"]),
            date_modification=datetime.fromisoformat(donnees["date_modification"]),
            visible=donnees.get("visible", True),
            analyse_par_ia=donnees.get("analyse_par_ia", False)
        )
    
    def ajouter_etiquette(self, etiquette: str) -> None:
        """Ajoute une étiquette au nœud."""
        self.etiquettes.add(etiquette)
    
    def supprimer_etiquette(self, etiquette: str) -> None:
        """Supprime une étiquette du nœud."""
        self.etiquettes.discard(etiquette)
    
    def mettre_a_jour_metadonnee(self, cle: str, valeur: Any) -> None:
        """Met à jour une métadonnée."""
        self.metadonnees[cle] = valeur
    
    def definir_couche(self, couche: CoucheArchitecture) -> None:
        """Définit la couche architecturale du nœud."""
        self.couche = couche
