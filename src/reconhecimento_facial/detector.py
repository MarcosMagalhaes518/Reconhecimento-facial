"""
Módulo para detecção de faces em imagens
"""

import cv2
import face_recognition
import numpy as np
from typing import List, Tuple


class DetectorFacial:
    """
    Classe para detectar faces em imagens usando face_recognition e OpenCV
    """
    
    def __init__(self, modelo: str = "hog"):
        """
        Inicializa o detector facial
        
        Args:
            modelo: Modelo de detecção ('hog' para CPU ou 'cnn' para GPU)
        """
        self.modelo = modelo
    
    def detectar_faces(self, imagem_path: str) -> Tuple[List, np.ndarray]:
        """
        Detecta faces em uma imagem
        
        Args:
            imagem_path: Caminho para a imagem
            
        Returns:
            Tuple contendo lista de localizações das faces e a imagem carregada
        """
        # Carregar imagem
        imagem = face_recognition.load_image_file(imagem_path)
        
        # Detectar faces
        localizacoes_faces = face_recognition.face_locations(imagem, model=self.modelo)
        
        return localizacoes_faces, imagem
    
    def desenhar_retangulos(self, imagem: np.ndarray, localizacoes: List) -> np.ndarray:
        """
        Desenha retângulos ao redor das faces detectadas
        
        Args:
            imagem: Imagem em formato numpy array
            localizacoes: Lista de localizações das faces
            
        Returns:
            Imagem com retângulos desenhados
        """
        # Converter de RGB para BGR (OpenCV usa BGR)
        imagem_bgr = cv2.cvtColor(imagem, cv2.COLOR_RGB2BGR)
        
        # Desenhar retângulo para cada face
        for (top, right, bottom, left) in localizacoes:
            cv2.rectangle(imagem_bgr, (left, top), (right, bottom), (0, 255, 0), 2)
        
        return imagem_bgr
    
    def contar_faces(self, imagem_path: str) -> int:
        """
        Conta o número de faces em uma imagem
        
        Args:
            imagem_path: Caminho para a imagem
            
        Returns:
            Número de faces detectadas
        """
        localizacoes, _ = self.detectar_faces(imagem_path)
        return len(localizacoes)
