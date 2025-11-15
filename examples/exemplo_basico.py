"""
Exemplo básico de uso do sistema de reconhecimento facial
"""

import sys
import os

# Adicionar o diretório src ao path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from reconhecimento_facial import ReconhecedorFacial, DetectorFacial
from reconhecimento_facial.utils import desenhar_resultados, salvar_imagem
import face_recognition


def exemplo_deteccao():
    """
    Exemplo de detecção de faces
    """
    print("=" * 50)
    print("EXEMPLO 1: Detecção de Faces")
    print("=" * 50)
    
    detector = DetectorFacial(modelo="hog")
    
    # Verificar se existe imagem de teste
    caminho_imagem = "data/unknown_faces/teste.jpg"
    
    if not os.path.exists(caminho_imagem):
        print(f"\n⚠ Imagem não encontrada: {caminho_imagem}")
        print("Por favor, adicione uma imagem de teste em data/unknown_faces/")
        return
    
    # Detectar faces
    localizacoes, imagem = detector.detectar_faces(caminho_imagem)
    num_faces = len(localizacoes)
    
    print(f"\n✓ {num_faces} face(s) detectada(s) na imagem!")
    
    # Desenhar retângulos
    if num_faces > 0:
        imagem_anotada = detector.desenhar_retangulos(imagem, localizacoes)
        salvar_imagem(imagem_anotada, "data/unknown_faces/resultado_deteccao.jpg")


def exemplo_reconhecimento():
    """
    Exemplo de reconhecimento de faces
    """
    print("\n" + "=" * 50)
    print("EXEMPLO 2: Reconhecimento de Faces")
    print("=" * 50)
    
    reconhecedor = ReconhecedorFacial()
    
    # Verificar se existem faces conhecidas
    dir_conhecidas = "data/known_faces"
    
    if not os.path.exists(dir_conhecidas) or not os.listdir(dir_conhecidas):
        print(f"\n⚠ Nenhuma face conhecida encontrada em {dir_conhecidas}")
        print("Por favor, crie subpastas com o nome de cada pessoa")
        print("e adicione fotos dessas pessoas nas respectivas pastas.")
        return
    
    # Carregar faces conhecidas
    print(f"\nCarregando faces conhecidas de: {dir_conhecidas}")
    reconhecedor.carregar_faces_conhecidas(dir_conhecidas)
    
    # Verificar se existe imagem para reconhecer
    caminho_teste = "data/unknown_faces/teste.jpg"
    
    if not os.path.exists(caminho_teste):
        print(f"\n⚠ Imagem de teste não encontrada: {caminho_teste}")
        return
    
    # Reconhecer faces
    print(f"\nReconhecendo faces em: {caminho_teste}")
    resultados = reconhecedor.reconhecer_face(caminho_teste)
    
    # Mostrar resultados
    print(f"\n✓ Resultados do reconhecimento:")
    for i, resultado in enumerate(resultados, 1):
        print(f"\nFace {i}:")
        print(f"  Nome: {resultado['nome']}")
        print(f"  Confiança: {resultado['confianca']:.2f}%")
    
    # Salvar imagem com anotações
    if resultados:
        imagem = face_recognition.load_image_file(caminho_teste)
        imagem_anotada = desenhar_resultados(imagem, resultados)
        salvar_imagem(imagem_anotada, "data/unknown_faces/resultado_reconhecimento.jpg")


def main():
    """
    Função principal
    """
    print("\n🔍 Sistema de Reconhecimento Facial")
    print("=" * 50)
    
    # Criar diretórios se não existirem
    os.makedirs("data/known_faces", exist_ok=True)
    os.makedirs("data/unknown_faces", exist_ok=True)
    
    # Executar exemplos
    exemplo_deteccao()
    exemplo_reconhecimento()
    
    print("\n" + "=" * 50)
    print("✓ Exemplos concluídos!")
    print("=" * 50)


if __name__ == "__main__":
    main()
