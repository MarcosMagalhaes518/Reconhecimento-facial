"""
Módulo de Reconhecimento Facial
Sistema completo para detecção e reconhecimento de faces em Python
"""

from .reconhecedor import ReconhecedorFacial
from .detector import DetectorFacial

__version__ = "1.0.0"
__all__ = ["ReconhecedorFacial", "DetectorFacial"]
