"""
Représentation d'une arête dans le graphe d'architecture.
"""

from enum import Enum
from typing import Dict, Optional, Any
from dataclasses import dataclass, field
from datetime import datetime


class TypeArete(Enum):
    """Types de relations entre nœuds."""
    IMPORT = "import"
    APPEL_FONCTION = "appel_fonction"
    HERITAGE = "heritage"
    IMPLEMENTATION = "implementation"
    DEPENDANCE_PAQUET = "dependance_paquet"
    APPEL_HTTP = "appel_http"
    APPEL_GRPC = "appel_grpc"
    FLUX_DONNEES = "flux_donnees"
    ECHANGE_MESSAGE = "echange_message"
    CONTENU = "contenu"
    REFERENCE = "reference"
    INSTANCIATION = "instanciation"
    UTILISATION = "utilisation"


class ForceArete(Enum):
    """Force de la relation (pour la visualisation)."""
    FAIBLE = 1
    MOYENNE = 2
    FORTE = 3
    CRITIQUE = 4


@dataclass
class Arete:
    """Représente une relation entre deux composants."""
    
    identifiant: str
    source: str
    cible: str
    type_arete: TypeArete
    force: ForceArete = ForceArete.MOYENNE
    metadonnees: Dict = field(default_factory=dict)
    date_creation: datetime = field(default_factory=datetime.now)
    date_modification: datetime = field(default_factory=datetime.now)
    visible: bool = True
    
    def vers_dictionnaire(self) -> Dict:
        """Convertit l'arête en dictionnaire pour la sérialisation."""
        return {
            "identifiant": self.identifiant,
            "source": self.source,
            "cible": self.cible,
            "type_arete": self.type_arete.value,
            "force": self.force.value,
            "metadonnees": self.metadonnees,
            "date_creation": self.date_creation.isoformat(),
            "date_modification": self.date_modification.isoformat(),
            "visible": self.visible
        }
    
    @classmethod
    def depuis_dictionnaire(cls, donnees: Dict) -> "Arete":
        """Crée une arête depuis un dictionnaire."""
        return cls(
            identifiant=donnees["identifiant"],
            source=donnees["source"],
            cible=donnees["cible"],
            type_arete=TypeArete(donnees["type_arete"]),
            force=ForceArete(donnees["force"]),
            metadonnees=donnees.get("metadonnees", {}),
            date_creation=datetime.fromisoformat(donnees["date_creation"]),
            date_modification=datetime.fromisoformat(donnees["date_modification"]),
            visible=donnees.get("visible", True)
        )
    
    def mettre_a_jour_metadonnee(self, cle: str, valeur: Any) -> None:
        """Met à jour une métadonnée."""
        self.metadonnees[cle] = valeur
