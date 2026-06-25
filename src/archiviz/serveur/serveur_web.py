"""
Serveur web FastAPI avec WebSocket pour la mise à jour en temps réel.
"""

import asyncio
import json
import logging
from typing import Set, Optional
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path

from archiviz.graphe.modele_graphe import ModeleGraphe
from archiviz.analyseur.gestionnaire_analyse import GestionnaireAnalyse
from archiviz.surveillance.observateur_fichiers import ObservateurFichiers
from archiviz.assistance_ia.correcteur_couches import CorrecteurCouches
from archiviz.utils.gestionnaire_erreurs import GestionnaireErreurs, gerer_erreur


logger = logging.getLogger(__name__)


class GestionnaireConnexionsWebSocket:
    """Gestionnaire des connexions WebSocket."""
    
    def __init__(self):
        """Initialise le gestionnaire de connexions."""
        self.connexions_actives: Set[WebSocket] = set()
    
    async def connecter(self, websocket: WebSocket) -> None:
        """Accepte une nouvelle connexion WebSocket."""
        await websocket.accept()
        self.connexions_actives.add(websocket)
        logger.info(f"Nouvelle connexion WebSocket. Total: {len(self.connexions_actives)}")
    
    def deconnecter(self, websocket: WebSocket) -> None:
        """Supprime une connexion WebSocket."""
        self.connexions_actives.discard(websocket)
        logger.info(f"Déconnexion WebSocket. Total: {len(self.connexions_actives)}")
    
    async def diffuser(self, message: dict) -> None:
        """Diffuse un message à toutes les connexions actives."""
        if not self.connexions_actives:
            return
        
        message_json = json.dumps(message)
        deconnectes = set()
        
        for connexion in self.connexions_actives:
            try:
                await connexion.send_text(message_json)
            except Exception:
                deconnectes.add(connexion)
        
        # Nettoyer les connexions déconnectées
        for connexion in deconnectes:
            self.deconnecter(connexion)


class ServeurWeb:
    """Serveur web FastAPI avec WebSocket."""
    
    def __init__(self, hote: str = "localhost", port: int = 8000):
        """Initialise le serveur web."""
        self.hote = hote
        self.port = port
        self.app = FastAPI(title="Archiviz", version="0.1.0")
        
        # Initialiser les composants
        self.modele_graphe = ModeleGraphe()
        self.gestionnaire_analyse = GestionnaireAnalyse(self.modele_graphe)
        self.observateur_fichiers = ObservateurFichiers(
            self.gestionnaire_analyse,
            rappel_modification=self._sur_modification_fichier
        )
        self.correcteur_couches = CorrecteurCouches(self.modele_graphe)
        self.gestionnaire_erreurs = GestionnaireErreurs()
        
        # Gestionnaire WebSocket
        self.gestionnaire_websocket = GestionnaireConnexionsWebSocket()
        
        # Configurer l'application
        self._configurer_middleware()
        self._configurer_routes()
    
    def _configurer_middleware(self) -> None:
        """Configure le middleware CORS."""
        self.app.add_middleware(
            CORSMiddleware,
            allow_origins=["*"],
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        )
    
    def _configurer_routes(self) -> None:
        """Configure les routes de l'application."""
        
        @self.app.get("/")
        async def racine():
            """Route racine servant l'interface web."""
            chemin_html = Path(__file__).parent.parent / "interface_web" / "index.html"
            if chemin_html.exists():
                with open(chemin_html, "r", encoding="utf-8") as f:
                    return HTMLResponse(content=f.read())
            return HTMLResponse(content="<h1>Archiviz - Interface non trouvée</h1>")
        
        @self.app.get("/api/graphe")
        async def obtenir_graphe():
            """Retourne le graphe complet."""
            return self.modele_graphe.vers_dictionnaire()
        
        @self.app.get("/api/statistiques")
        async def obtenir_statistiques():
            """Retourne les statistiques d'analyse."""
            return self.gestionnaire_analyse.obtenir_statistiques()
        
        @self.app.get("/api/nœuds/{identifiant}")
        async def obtenir_noeud(identifiant: str):
            """Retourne un nœud spécifique."""
            noeud = self.modele_graphe.obtenir_noeud(identifiant)
            if noeud:
                return noeud.vers_dictionnaire()
            return {"erreur": "Nœud non trouvé"}
        
        @self.app.post("/api/corriger_couches")
        async def corriger_couches():
            """Corrige automatiquement les couches détachées."""
            try:
                corrections = self.correcteur_couches.corriger_couches()
                return corrections
            except Exception as e:
                self.gestionnaire_erreurs.log_erreur("Erreur lors de la correction des couches", e)
                return {"erreur": str(e), "total": 0, "corrigees": 0, "echouees": 0, "details": []}
        
        @self.app.get("/api/rapport_couches")
        async def obtenir_rapport_couches():
            """Retourne le rapport des couches."""
            try:
                rapport = self.correcteur_couches.obtenir_rapport_couches()
                return rapport
            except Exception as e:
                self.gestionnaire_erreurs.log_erreur("Erreur lors de l'obtention du rapport", e)
                return {"erreur": str(e)}
        
        @self.app.get("/api/erreurs")
        async def obtenir_erreurs():
            """Retourne les erreurs et avertissements."""
            return {
                "erreurs": self.gestionnaire_erreurs.obtenir_erreurs(),
                "avertissements": self.gestionnaire_erreurs.obtenir_avertissements()
            }
        
        @self.app.websocket("/ws")
        async def websocket_endpoint(websocket: WebSocket):
            """Endpoint WebSocket pour les mises à jour en temps réel."""
            await self.gestionnaire_websocket.connecter(websocket)
            
            try:
                # Envoyer le graphe initial
                await websocket.send_text(json.dumps({
                    "type": "graphe_complet",
                    "donnees": self.modele_graphe.vers_dictionnaire()
                }))
                
                # Garder la connexion ouverte
                while True:
                    await websocket.receive_text()
                    
            except WebSocketDisconnect:
                self.gestionnaire_websocket.deconnecter(websocket)
            except Exception as e:
                logger.error(f"Erreur WebSocket: {e}")
                self.gestionnaire_websocket.deconnecter(websocket)
    
    def _sur_modification_fichier(self, type_evenement: str, chemin_fichier: str) -> None:
        """Callback appelé lors d'une modification de fichier."""
        asyncio.create_task(self.gestionnaire_websocket.diffuser({
            "type": "modification_fichier",
            "evenement": type_evenement,
            "chemin": chemin_fichier,
            "graphe": self.modele_graphe.vers_dictionnaire()
        }))
    
    def analyser_projet(self, chemin_repertoire: str) -> None:
        """Analyse un projet et démarre la surveillance."""
        self.gestionnaire_analyse.analyser_repertoire(chemin_repertoire)
        self.observateur_fichiers.demarrer(chemin_repertoire)
        logger.info(f"Analyse terminée pour {chemin_repertoire}")
    
    def demarrer(self) -> None:
        """Démarre le serveur web."""
        import uvicorn
        logger.info(f"Démarrage du serveur sur {self.hote}:{self.port}")
        uvicorn.run(self.app, host=self.hote, port=self.port, log_level="info")
    
    def arreter(self) -> None:
        """Arrête le serveur et la surveillance."""
        self.observateur_fichiers.arreter()
        logger.info("Serveur et surveillance arrêtés")
