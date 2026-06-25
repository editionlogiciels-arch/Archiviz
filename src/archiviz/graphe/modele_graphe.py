"""
Modèle de graphe unifié pour l'architecture du projet.
"""

import hashlib
import networkx as nx
from typing import Dict, List, Set, Optional, Tuple
from datetime import datetime
from collections import defaultdict

from archiviz.graphe.noeud import Noeud, TypeNoeud, CoucheArchitecture
from archiviz.graphe.arete import Arete, TypeArete, ForceArete


class ModeleGraphe:
    """Modèle de graphe unifié représentant l'architecture du projet."""
    
    def __init__(self):
        """Initialise le modèle de graphe."""
        self.noeuds: Dict[str, Noeud] = {}
        self.aretes: Dict[str, Arete] = {}
        self.graphe: nx.DiGraph = nx.DiGraph()
        self._index_noeuds_par_chemin: Dict[str, Set[str]] = defaultdict(set)
        self._index_noeuds_par_type: Dict[TypeNoeud, Set[str]] = defaultdict(set)
        self._index_noeuds_par_couche: Dict[CoucheArchitecture, Set[str]] = defaultdict(set)
        self._index_aretes_par_type: Dict[TypeArete, Set[str]] = defaultdict(set)
    
    def ajouter_noeud(self, noeud: Noeud) -> None:
        """Ajoute un nœud au graphe."""
        if noeud.identifiant in self.noeuds:
            return
        
        self.noeuds[noeud.identifiant] = noeud
        self.graphe.add_node(noeud.identifiant, **noeud.vers_dictionnaire())
        self._index_noeuds_par_chemin[noeud.chemin].add(noeud.identifiant)
        self._index_noeuds_par_type[noeud.type_noeud].add(noeud.identifiant)
        if noeud.couche:
            self._index_noeuds_par_couche[noeud.couche].add(noeud.identifiant)
    
    def supprimer_noeud(self, identifiant: str) -> None:
        """Supprime un nœud du graphe."""
        if identifiant not in self.noeuds:
            return
        
        noeud = self.noeuds[identifiant]
        self._index_noeuds_par_chemin[noeud.chemin].discard(identifiant)
        self._index_noeuds_par_type[noeud.type_noeud].discard(identifiant)
        if noeud.couche:
            self._index_noeuds_par_couche[noeud.couche].discard(identifiant)
        
        # Supprimer les arêtes connectées
        aretes_a_supprimer = [
            arete_id for arete_id, arete in self.aretes.items()
            if arete.source == identifiant or arete.cible == identifiant
        ]
        for arete_id in aretes_a_supprimer:
            self.supprimer_arete(arete_id)
        
        del self.noeuds[identifiant]
        self.graphe.remove_node(identifiant)
    
    def obtenir_noeud(self, identifiant: str) -> Optional[Noeud]:
        """Récupère un nœud par son identifiant."""
        return self.noeuds.get(identifiant)
    
    def obtenir_noeuds_par_chemin(self, chemin: str) -> List[Noeud]:
        """Récupère tous les nœuds associés à un chemin."""
        identifiants = self._index_noeuds_par_chemin.get(chemin, set())
        return [self.noeuds[id] for id in identifiants if id in self.noeuds]
    
    def obtenir_noeuds_par_type(self, type_noeud: TypeNoeud) -> List[Noeud]:
        """Récupère tous les nœuds d'un type donné."""
        identifiants = self._index_noeuds_par_type.get(type_noeud, set())
        return [self.noeuds[id] for id in identifiants if id in self.noeuds]
    
    def obtenir_noeuds_par_couche(self, couche: CoucheArchitecture) -> List[Noeud]:
        """Récupère tous les nœuds d'une couche donnée."""
        identifiants = self._index_noeuds_par_couche.get(couche, set())
        return [self.noeuds[id] for id in identifiants if id in self.noeuds]
    
    def ajouter_arete(self, arete: Arete) -> None:
        """Ajoute une arête au graphe."""
        if arete.identifiant in self.aretes:
            return
        
        if arete.source not in self.noeuds or arete.cible not in self.noeuds:
            return
        
        self.aretes[arete.identifiant] = arete
        self.graphe.add_edge(
            arete.source, arete.cible,
            **arete.vers_dictionnaire()
        )
        self._index_aretes_par_type[arete.type_arete].add(arete.identifiant)
    
    def supprimer_arete(self, identifiant: str) -> None:
        """Supprime une arête du graphe."""
        if identifiant not in self.aretes:
            return
        
        arete = self.aretes[identifiant]
        self._index_aretes_par_type[arete.type_arete].discard(identifiant)
        
        del self.aretes[identifiant]
        if self.graphe.has_edge(arete.source, arete.cible):
            self.graphe.remove_edge(arete.source, arete.cible)
    
    def obtenir_arete(self, identifiant: str) -> Optional[Arete]:
        """Récupère une arête par son identifiant."""
        return self.aretes.get(identifiant)
    
    def obtenir_aretes_par_type(self, type_arete: TypeArete) -> List[Arete]:
        """Récupère toutes les arêtes d'un type donné."""
        identifiants = self._index_aretes_par_type.get(type_arete, set())
        return [self.aretes[id] for id in identifiants if id in self.aretes]
    
    def obtenir_aretes_sortantes(self, identifiant_noeud: str) -> List[Arete]:
        """Récupère toutes les arêtes sortantes d'un nœud."""
        return [self.aretes[arete_id] for arete_id in self.aretes
                if self.aretes[arete_id].source == identifiant_noeud]
    
    def obtenir_aretes_entrantes(self, identifiant_noeud: str) -> List[Arete]:
        """Récupère toutes les arêtes entrantes d'un nœud."""
        return [self.aretes[arete_id] for arete_id in self.aretes
                if self.aretes[arete_id].cible == identifiant_noeud]
    
    def detecter_cycles(self) -> List[List[str]]:
        """Détecte les cycles dans le graphe."""
        try:
            cycles = list(nx.simple_cycles(self.graphe))
            return cycles
        except nx.NetworkXError:
            return []
    
    def detecter_composants_fortement_connectes(self) -> List[Set[str]]:
        """Détecte les composants fortement connectés."""
        return list(nx.strongly_connected_components(self.graphe))
    
    def calculer_centralite(self) -> Dict[str, float]:
        """Calcule la centralité de tous les nœuds."""
        return nx.betweenness_centrality(self.graphe)
    
    def calculer_niveaux_hierarchie(self) -> Dict[str, int]:
        """Calcule les niveaux de hiérarchie des nœuds."""
        niveaux = {}
        for noeud in self.graphe.nodes():
            niveaux[noeud] = 0
        
        # Calcul basé sur les dépendances
        for _ in range(len(self.noeuds)):
            modifie = False
            for arete in self.aretes.values():
                if niveaux[arete.cible] <= niveaux[arete.source]:
                    niveaux[arete.cible] = niveaux[arete.source] + 1
                    modifie = True
            if not modifie:
                break
        
        return niveaux
    
    def generer_identifiant_noeud(self, chemin: str, nom: str, type_noeud: TypeNoeud) -> str:
        """Génère un identifiant unique pour un nœud."""
        contenu = f"{chemin}:{nom}:{type_noeud.value}"
        return hashlib.sha256(contenu.encode()).hexdigest()[:16]
    
    def generer_identifiant_arete(self, source: str, cible: str, type_arete: TypeArete) -> str:
        """Génère un identifiant unique pour une arête."""
        contenu = f"{source}:{cible}:{type_arete.value}"
        return hashlib.sha256(contenu.encode()).hexdigest()[:16]
    
    def vers_dictionnaire(self) -> Dict:
        """Convertit le graphe en dictionnaire pour la sérialisation."""
        return {
            "noeuds": [noeud.vers_dictionnaire() for noeud in self.noeuds.values()],
            "aretes": [arete.vers_dictionnaire() for arete in self.aretes.values()],
            "statistiques": {
                "nombre_noeuds": len(self.noeuds),
                "nombre_aretes": len(self.aretes),
                "nombre_cycles": len(self.detecter_cycles()),
                "nombre_composants_fortement_connectes": len(self.detecter_composants_fortement_connectes())
            }
        }
    
    def vider(self) -> None:
        """Vide le graphe."""
        self.noeuds.clear()
        self.aretes.clear()
        self.graphe.clear()
        self._index_noeuds_par_chemin.clear()
        self._index_noeuds_par_type.clear()
        self._index_noeuds_par_couche.clear()
        self._index_aretes_par_type.clear()
