"""
Correcteur automatique des couches architecturales détachées ou incorrectes.
"""

from typing import List, Dict, Set, Tuple
from collections import defaultdict

from archiviz.graphe.modele_graphe import ModeleGraphe
from archiviz.graphe.noeud import Noeud, TypeNoeud, CoucheArchitecture
from archiviz.utils.gestionnaire_erreurs import GestionnaireErreurs, gerer_erreur


class CorrecteurCouches:
    """Détecte et corrige automatiquement les couches architecturales incorrectes."""
    
    def __init__(self, modele_graphe: ModeleGraphe):
        """Initialise le correcteur de couches."""
        self.modele_graphe = modele_graphe
        self.gestionnaire_erreurs = GestionnaireErreurs()
    
    @gerer_erreur
    def detecter_couches_detachees(self) -> List[Dict]:
        """Détecte les nœuds qui sont dans des couches incohérentes."""
        couches_detachees = []
        
        # Analyser chaque nœud
        for noeud in self.modele_graphe.noeuds.values():
            couche_actuelle = noeud.couche
            couche_suggeree = self._determiner_couche_suggeree(noeud)
            
            if couche_actuelle != couche_suggeree:
                couches_detachees.append({
                    "noeud_id": noeud.identifiant,
                    "nom": noeud.nom,
                    "couche_actuelle": couche_actuelle.value if couche_actuelle else "non définie",
                    "couche_suggeree": couche_suggeree.value,
                    "raison": self._obtenir_raison_correction(noeud, couche_suggeree)
                })
        
        return couches_detachees
    
    @gerer_erreur
    def corriger_couches(self) -> Dict:
        """Corrige automatiquement les couches détachées."""
        couches_detachees = self.detecter_couches_detachees()
        corrections = {
            "total": len(couches_detachees),
            "corrigees": 0,
            "echouees": 0,
            "details": []
        }
        
        for info in couches_detachees:
            noeud = self.modele_graphe.obtenir_noeud(info["noeud_id"])
            if noeud:
                try:
                    couche_suggeree = CoucheArchitecture(info["couche_suggeree"])
                    noeud.definir_couche(couche_suggeree)
                    corrections["corrigees"] += 1
                    corrections["details"].append({
                        "noeud": info["nom"],
                        "ancienne_couche": info["couche_actuelle"],
                        "nouvelle_couche": couche_suggeree.value,
                        "statut": "succès"
                    })
                    self.gestionnaire_erreurs.log_info(
                        f"Couches corrigées: {info['nom']} -> {couche_suggeree.value}"
                    )
                except Exception as e:
                    corrections["echouees"] += 1
                    corrections["details"].append({
                        "noeud": info["nom"],
                        "statut": "échec",
                        "erreur": str(e)
                    })
                    self.gestionnaire_erreurs.log_erreur(
                        f"Échec correction couche pour {info['nom']}",
                        exception=e
                    )
        
        return corrections
    
    def _determiner_couche_suggeree(self, noeud: Noeud) -> CoucheArchitecture:
        """Détermine la couche suggérée pour un nœud."""
        chemin = noeud.chemin.lower()
        nom = noeud.nom.lower()
        type_noeud = noeud.type_noeud
        
        # Analyse basée sur le chemin
        if any(mot in chemin for mot in ["controller", "api", "handler", "view", "web"]):
            return CoucheArchitecture.PRESENTATION
        elif any(mot in chemin for mot in ["service", "usecase", "application", "business"]):
            return CoucheArchitecture.APPLICATION
        elif any(mot in chemin for mot in ["model", "entity", "domain", "dto"]):
            return CoucheArchitecture.DOMAINE
        elif any(mot in chemin for mot in ["repository", "dao", "persistence", "database", "db"]):
            return CoucheArchitecture.PERSISTANCE
        elif any(mot in chemin for mot in ["config", "infrastructure", "util", "helper"]):
            return CoucheArchitecture.INFRASTRUCTURE
        
        # Analyse basée sur le type de nœud
        if type_noeud == TypeNoeud.CONTROLEUR:
            return CoucheArchitecture.PRESENTATION
        elif type_noeud == TypeNoeud.SERVICE:
            return CoucheArchitecture.APPLICATION
        elif type_noeud == TypeNoeud.MODULE:
            return CoucheArchitecture.DOMAINE
        elif type_noeud == TypeNoeud.DONNEES:
            return CoucheArchitecture.PERSISTANCE
        
        # Analyse basée sur les relations
        aretes_sortantes = self.modele_graphe.obtenir_aretes_sortantes(noeud.identifiant)
        aretes_entrantes = self.modele_graphe.obtenir_aretes_entrantes(noeud.identifiant)
        
        # Si le nœud a beaucoup de dépendances entrantes, c'est probablement du domaine
        if len(aretes_entrantes) > len(aretes_sortantes) * 2:
            return CoucheArchitecture.DOMAINE
        
        # Si le nœud dépend de beaucoup de services, c'est probablement de la présentation
        if len(aretes_sortantes) > 3:
            return CoucheArchitecture.PRESENTATION
        
        # Par défaut
        return CoucheArchitecture.NON_DEFINIE
    
    def _obtenir_raison_correction(self, noeud: Noeud, couche_suggeree: CoucheArchitecture) -> str:
        """Retourne la raison de la correction suggérée."""
        chemin = noeud.chemin.lower()
        
        if couche_suggeree == CoucheArchitecture.PRESENTATION:
            if "controller" in chemin:
                return "Contient 'controller' dans le chemin"
            elif "api" in chemin:
                return "Contient 'api' dans le chemin"
        elif couche_suggeree == CoucheArchitecture.APPLICATION:
            if "service" in chemin:
                return "Contient 'service' dans le chemin"
        elif couche_suggeree == CoucheArchitecture.DOMAINE:
            if "model" in chemin:
                return "Contient 'model' dans le chemin"
        elif couche_suggeree == CoucheArchitecture.PERSISTANCE:
            if "repository" in chemin:
                return "Contient 'repository' dans le chemin"
        
        return f"Basé sur le type {noeud.type_noeud.value} et les relations"
    
    @gerer_erreur
    def detecter_incoherence_architecturale(self) -> List[Dict]:
        """Détecte les incohérences dans l'architecture."""
        incoherences = []
        
        # Vérifier les violations de dépendances entre couches
        for arete in self.modele_graphe.aretes.values():
            source = self.modele_graphe.obtenir_noeud(arete.source)
            cible = self.modele_graphe.obtenir_noeud(arete.cible)
            
            if not source or not cible:
                continue
            
            couche_source = source.couche
            couche_cible = cible.couche
            
            if not couche_source or not couche_cible:
                continue
            
            # Vérifier si la dépendance va dans le mauvais sens
            if self._est_violation_dependance(couche_source, couche_cible):
                incoherences.append({
                    "type": "violation_dependance",
                    "source": source.nom,
                    "couche_source": couche_source.value,
                    "cible": cible.nom,
                    "couche_cible": couche_cible.value,
                    "description": f"Dépendance de {couche_source.value} vers {couche_cible.value}"
                })
        
        return incoherences
    
    def _est_violation_dependance(self, couche_source: CoucheArchitecture, couche_cible: CoucheArchitecture) -> bool:
        """Vérifie si une dépendance est une violation architecturale."""
        # Ordre des couches (de haut en bas)
        ordre_couches = {
            CoucheArchitecture.PRESENTATION: 0,
            CoucheArchitecture.APPLICATION: 1,
            CoucheArchitecture.DOMAINE: 2,
            CoucheArchitecture.PERSISTANCE: 3,
            CoucheArchitecture.INFRASTRUCTURE: 4,
            CoucheArchitecture.NON_DEFINIE: 5
        }
        
        ordre_source = ordre_couches.get(couche_source, 5)
        ordre_cible = ordre_couches.get(couche_cible, 5)
        
        # Une dépendance vers une couche supérieure est une violation
        return ordre_source > ordre_cible
    
    @gerer_erreur
    def obtenir_rapport_couches(self) -> Dict:
        """Génère un rapport complet sur les couches."""
        couches_detachees = self.detecter_couches_detachees()
        incoherences = self.detecter_incoherence_architecturale()
        
        return {
            "couches_detachees": couches_detachees,
            "incoherences": incoherences,
            "statistiques": {
                "total_noeuds": len(self.modele_graphe.noeuds),
                "couches_detachees": len(couches_detachees),
                "incoherences": len(incoherences)
            }
        }
