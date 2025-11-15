"""
Módulo para reconhecimento de faces
"""

import face_recognition
import pickle
import os
from typing import List, Dict, Tuple
import numpy as np


class ReconhecedorFacial:
    """
    Classe para reconhecer e identificar faces usando encodings faciais
    """
    
    def __init__(self):
        """
        Inicializa o reconhecedor facial
        """
        self.encodings_conhecidos = []
        self.nomes_conhecidos = []
    
    def carregar_faces_conhecidas(self, diretorio: str) -> None:
        """
        Carrega e processa faces conhecidas de um diretório
        
        Args:
            diretorio: Diretório contendo subpastas com imagens de pessoas
                      (cada subpasta deve ter o nome da pessoa)
        """
        self.encodings_conhecidos = []
        self.nomes_conhecidos = []
        
        # Percorrer cada pessoa no diretório
        for nome_pessoa in os.listdir(diretorio):
            pasta_pessoa = os.path.join(diretorio, nome_pessoa)
            
            if not os.path.isdir(pasta_pessoa):
                continue
            
            # Processar cada imagem da pessoa
            for arquivo_imagem in os.listdir(pasta_pessoa):
                caminho_imagem = os.path.join(pasta_pessoa, arquivo_imagem)
                
                if not arquivo_imagem.lower().endswith(('.png', '.jpg', '.jpeg')):
                    continue
                
                try:
                    # Carregar imagem e obter encoding
                    imagem = face_recognition.load_image_file(caminho_imagem)
                    encodings = face_recognition.face_encodings(imagem)
                    
                    if encodings:
                        # Usar o primeiro encoding encontrado
                        self.encodings_conhecidos.append(encodings[0])
                        self.nomes_conhecidos.append(nome_pessoa)
                        print(f"✓ Face carregada: {nome_pessoa} - {arquivo_imagem}")
                    else:
                        print(f"✗ Nenhuma face encontrada em: {caminho_imagem}")
                        
                except Exception as e:
                    print(f"✗ Erro ao processar {caminho_imagem}: {str(e)}")
        
        print(f"\n{len(self.encodings_conhecidos)} faces conhecidas carregadas.")
    
    def reconhecer_face(self, imagem_path: str, tolerancia: float = 0.6) -> List[Dict]:
        """
        Reconhece faces em uma imagem comparando com faces conhecidas
        
        Args:
            imagem_path: Caminho para a imagem a ser analisada
            tolerancia: Threshold de similaridade (menor = mais restritivo)
            
        Returns:
            Lista de dicionários com informações das faces reconhecidas
        """
        # Carregar imagem desconhecida
        imagem_desconhecida = face_recognition.load_image_file(imagem_path)
        
        # Detectar faces e obter encodings
        localizacoes_faces = face_recognition.face_locations(imagem_desconhecida)
        encodings_desconhecidos = face_recognition.face_encodings(
            imagem_desconhecida, localizacoes_faces
        )
        
        resultados = []
        
        # Comparar cada face encontrada com as conhecidas
        for (top, right, bottom, left), encoding_desconhecido in zip(
            localizacoes_faces, encodings_desconhecidos
        ):
            # Comparar com todas as faces conhecidas
            correspondencias = face_recognition.compare_faces(
                self.encodings_conhecidos, encoding_desconhecido, tolerance=tolerancia
            )
            nome = "Desconhecido"
            confianca = 0.0
            
            # Calcular distâncias faciais
            if self.encodings_conhecidos:
                distancias_faciais = face_recognition.face_distance(
                    self.encodings_conhecidos, encoding_desconhecido
                )
                
                if len(distancias_faciais) > 0:
                    indice_melhor = np.argmin(distancias_faciais)
                    
                    if correspondencias[indice_melhor]:
                        nome = self.nomes_conhecidos[indice_melhor]
                        # Converter distância para confiança (0-100%)
                        confianca = (1 - distancias_faciais[indice_melhor]) * 100
            
            resultados.append({
                "nome": nome,
                "confianca": round(confianca, 2),
                "localizacao": {
                    "top": top,
                    "right": right,
                    "bottom": bottom,
                    "left": left
                }
            })
        
        return resultados
    
    def salvar_encodings(self, arquivo_saida: str) -> None:
        """
        Salva os encodings conhecidos em um arquivo
        
        Args:
            arquivo_saida: Caminho do arquivo para salvar
        """
        dados = {
            "encodings": self.encodings_conhecidos,
            "nomes": self.nomes_conhecidos
        }
        
        with open(arquivo_saida, "wb") as f:
            pickle.dump(dados, f)
        
        print(f"Encodings salvos em: {arquivo_saida}")
    
    def carregar_encodings(self, arquivo_entrada: str) -> None:
        """
        Carrega encodings conhecidos de um arquivo
        
        Args:
            arquivo_entrada: Caminho do arquivo para carregar
        """
        with open(arquivo_entrada, "rb") as f:
            dados = pickle.load(f)
        
        self.encodings_conhecidos = dados["encodings"]
        self.nomes_conhecidos = dados["nomes"]
        
        print(f"Encodings carregados de: {arquivo_entrada}")
        print(f"{len(self.encodings_conhecidos)} faces conhecidas carregadas.")
