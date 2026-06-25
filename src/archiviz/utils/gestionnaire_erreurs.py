"""
Gestionnaire d'erreurs et logging pour Archiviz.
"""

import logging
import sys
from typing import Optional, Callable, Any
from functools import wraps
from datetime import datetime
import traceback


class GestionnaireErreurs:
    """Gestionnaire centralisé des erreurs et logging."""
    
    _instance = None
    
    def __new__(cls):
        """Singleton pattern."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialise()
        return cls._instance
    
    def _initialise(self) -> None:
        """Initialise le gestionnaire d'erreurs."""
        self.logger = self._configurer_logger()
        self.erreurs: list = []
        self.avertissements: list = []
    
    def _configurer_logger(self) -> logging.Logger:
        """Configure le logger."""
        logger = logging.getLogger("archiviz")
        logger.setLevel(logging.DEBUG)
        
        # Handler console
        handler_console = logging.StreamHandler(sys.stdout)
        handler_console.setLevel(logging.INFO)
        formatter_console = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        handler_console.setFormatter(formatter_console)
        logger.addHandler(handler_console)
        
        # Handler fichier (optionnel)
        try:
            handler_fichier = logging.FileHandler('archiviz.log', encoding='utf-8')
            handler_fichier.setLevel(logging.DEBUG)
            formatter_fichier = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s',
                datefmt='%Y-%m-%d %H:%M:%S'
            )
            handler_fichier.setFormatter(formatter_fichier)
            logger.addHandler(handler_fichier)
        except Exception:
            pass
        
        return logger
    
    def log_erreur(self, message: str, exception: Optional[Exception] = None) -> None:
        """Log une erreur sans bloquer l'exécution."""
        self.logger.error(message)
        if exception:
            self.logger.debug(traceback.format_exc())
        
        self.erreurs.append({
            "timestamp": datetime.now().isoformat(),
            "message": message,
            "exception": str(exception) if exception else None
        })
    
    def log_avertissement(self, message: str) -> None:
        """Log un avertissement."""
        self.logger.warning(message)
        self.avertissements.append({
            "timestamp": datetime.now().isoformat(),
            "message": message
        })
    
    def log_info(self, message: str) -> None:
        """Log une information."""
        self.logger.info(message)
    
    def log_debug(self, message: str) -> None:
        """Log un message de debug."""
        self.logger.debug(message)
    
    def obtenir_erreurs(self) -> list:
        """Retourne la liste des erreurs."""
        return self.erreurs
    
    def obtenir_avertissements(self) -> list:
        """Retourne la liste des avertissements."""
        return self.avertissements
    
    def reinitialiser_erreurs(self) -> None:
        """Réinitialise les listes d'erreurs et avertissements."""
        self.erreurs = []
        self.avertissements = []


def gerer_erreur(func: Callable) -> Callable:
    """Décorateur pour gérer les erreurs sans bloquer."""
    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        gestionnaire = GestionnaireErreurs()
        try:
            return func(*args, **kwargs)
        except Exception as e:
            gestionnaire.log_erreur(
                f"Erreur dans {func.__name__}: {str(e)}",
                exception=e
            )
            return None
    return wrapper


def gerer_erreur_silencieuse(func: Callable) -> Callable:
    """Décorateur pour gérer les erreurs silencieusement."""
    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        gestionnaire = GestionnaireErreurs()
        try:
            return func(*args, **kwargs)
        except Exception:
            gestionnaire.log_debug(f"Erreur silencieuse dans {func.__name__}")
            return None
    return wrapper


def executer_sans_blocage(func: Callable, *args, **kwargs) -> Optional[Any]:
    """Exécute une fonction sans bloquer en cas d'erreur."""
    gestionnaire = GestionnaireErreurs()
    try:
        return func(*args, **kwargs)
    except Exception as e:
        gestionnaire.log_erreur(
            f"Erreur lors de l'exécution: {str(e)}",
            exception=e
        )
        return None
