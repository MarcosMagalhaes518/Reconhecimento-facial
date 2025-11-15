"""
Funções utilitárias para o sistema de reconhecimento facial
"""

import cv2
import numpy as np
from typing import List, Dict


def desenhar_resultados(imagem: np.ndarray, resultados: List[Dict]) -> np.ndarray:
    """
    Desenha os resultados do reconhecimento na imagem
    
    Args:
        imagem: Imagem em formato numpy array (RGB)
        resultados: Lista de resultados do reconhecimento
        
    Returns:
        Imagem com anotações desenhadas
    """
    # Converter de RGB para BGR (OpenCV usa BGR)
    imagem_anotada = cv2.cvtColor(imagem.copy(), cv2.COLOR_RGB2BGR)
    
    for resultado in resultados:
        loc = resultado["localizacao"]
        nome = resultado["nome"]
        confianca = resultado["confianca"]
        
        # Definir cor (verde para reconhecido, vermelho para desconhecido)
        cor = (0, 255, 0) if nome != "Desconhecido" else (0, 0, 255)
        
        # Desenhar retângulo ao redor da face
        cv2.rectangle(
            imagem_anotada,
            (loc["left"], loc["top"]),
            (loc["right"], loc["bottom"]),
            cor,
            2
        )
        
        # Preparar texto
        if nome != "Desconhecido":
            texto = f"{nome} ({confianca:.1f}%)"
        else:
            texto = "Desconhecido"
        
        # Desenhar fundo para o texto
        cv2.rectangle(
            imagem_anotada,
            (loc["left"], loc["bottom"]),
            (loc["right"], loc["bottom"] + 30),
            cor,
            cv2.FILLED
        )
        
        # Desenhar texto
        cv2.putText(
            imagem_anotada,
            texto,
            (loc["left"] + 6, loc["bottom"] + 20),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (255, 255, 255),
            1
        )
    
    return imagem_anotada


def salvar_imagem(imagem: np.ndarray, caminho_saida: str) -> None:
    """
    Salva uma imagem em disco
    
    Args:
        imagem: Imagem em formato numpy array
        caminho_saida: Caminho onde salvar a imagem
    """
    cv2.imwrite(caminho_saida, imagem)
    print(f"Imagem salva em: {caminho_saida}")


def mostrar_imagem(imagem: np.ndarray, titulo: str = "Imagem") -> None:
    """
    Mostra uma imagem em uma janela
    
    Args:
        imagem: Imagem em formato numpy array
        titulo: Título da janela
    """
    cv2.imshow(titulo, imagem)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
