"""
Exemplo de reconhecimento facial em tempo real usando webcam
"""

import sys
import os
import cv2

# Adicionar o diretório src ao path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from reconhecimento_facial import ReconhecedorFacial
import face_recognition
import numpy as np


def reconhecimento_tempo_real():
    """
    Realiza reconhecimento facial em tempo real usando a webcam
    """
    print("=" * 50)
    print("Reconhecimento Facial em Tempo Real")
    print("=" * 50)
    
    # Inicializar reconhecedor
    reconhecedor = ReconhecedorFacial()
    
    # Verificar e carregar faces conhecidas
    dir_conhecidas = "data/known_faces"
    
    if not os.path.exists(dir_conhecidas) or not os.listdir(dir_conhecidas):
        print(f"\n⚠ Nenhuma face conhecida encontrada em {dir_conhecidas}")
        print("O sistema detectará faces, mas não poderá reconhecê-las.")
        usar_reconhecimento = False
    else:
        print(f"\nCarregando faces conhecidas de: {dir_conhecidas}")
        reconhecedor.carregar_faces_conhecidas(dir_conhecidas)
        usar_reconhecimento = True
    
    # Iniciar captura de vídeo
    print("\n▶ Iniciando webcam...")
    print("Pressione 'q' para sair\n")
    
    video_capture = cv2.VideoCapture(0)
    
    if not video_capture.isOpened():
        print("✗ Erro ao abrir a webcam!")
        return
    
    # Variáveis para processar apenas alguns frames (otimização)
    processar_este_frame = True
    contador_frames = 0
    
    while True:
        # Capturar frame
        ret, frame = video_capture.read()
        
        if not ret:
            print("✗ Erro ao capturar frame")
            break
        
        # Processar apenas a cada 2 frames para melhorar performance
        if processar_este_frame:
            # Redimensionar frame para processamento mais rápido
            frame_pequeno = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
            
            # Converter de BGR (OpenCV) para RGB (face_recognition)
            rgb_frame_pequeno = cv2.cvtColor(frame_pequeno, cv2.COLOR_BGR2RGB)
            
            # Detectar faces
            localizacoes_faces = face_recognition.face_locations(rgb_frame_pequeno)
            
            nomes_faces = []
            
            if usar_reconhecimento and localizacoes_faces:
                # Obter encodings das faces detectadas
                encodings_faces = face_recognition.face_encodings(
                    rgb_frame_pequeno, localizacoes_faces
                )
                
                # Identificar cada face
                for encoding_face in encodings_faces:
                    # Comparar com faces conhecidas
                    correspondencias = face_recognition.compare_faces(
                        reconhecedor.encodings_conhecidos, encoding_face
                    )
                    nome = "Desconhecido"
                    
                    # Calcular distâncias
                    if reconhecedor.encodings_conhecidos:
                        distancias_faciais = face_recognition.face_distance(
                            reconhecedor.encodings_conhecidos, encoding_face
                        )
                        
                        indice_melhor = np.argmin(distancias_faciais)
                        if correspondencias[indice_melhor]:
                            nome = reconhecedor.nomes_conhecidos[indice_melhor]
                    
                    nomes_faces.append(nome)
            else:
                nomes_faces = ["Face detectada"] * len(localizacoes_faces)
        
        processar_este_frame = not processar_este_frame
        contador_frames += 1
        
        # Desenhar resultados
        for (top, right, bottom, left), nome in zip(localizacoes_faces, nomes_faces):
            # Escalar coordenadas de volta para tamanho original
            top *= 4
            right *= 4
            bottom *= 4
            left *= 4
            
            # Definir cor
            cor = (0, 255, 0) if nome != "Desconhecido" and nome != "Face detectada" else (0, 0, 255)
            
            # Desenhar retângulo
            cv2.rectangle(frame, (left, top), (right, bottom), cor, 2)
            
            # Desenhar label com fundo
            cv2.rectangle(frame, (left, bottom - 35), (right, bottom), cor, cv2.FILLED)
            cv2.putText(frame, nome, (left + 6, bottom - 6),
                       cv2.FONT_HERSHEY_DUPLEX, 0.6, (255, 255, 255), 1)
        
        # Adicionar informações no frame
        cv2.putText(frame, f"Faces: {len(localizacoes_faces)}", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        cv2.putText(frame, "Pressione 'q' para sair", (10, frame.shape[0] - 10),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        # Mostrar frame
        cv2.imshow('Reconhecimento Facial - Webcam', frame)
        
        # Sair se 'q' for pressionado
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    # Liberar recursos
    video_capture.release()
    cv2.destroyAllWindows()
    
    print("\n✓ Webcam encerrada")
    print(f"Total de frames processados: {contador_frames}")


def main():
    """
    Função principal
    """
    print("\n🎥 Sistema de Reconhecimento Facial em Tempo Real")
    
    # Criar diretórios se não existirem
    os.makedirs("data/known_faces", exist_ok=True)
    
    try:
        reconhecimento_tempo_real()
    except KeyboardInterrupt:
        print("\n\n✓ Programa interrompido pelo usuário")
    except Exception as e:
        print(f"\n✗ Erro: {str(e)}")
    
    print("\n" + "=" * 50)


if __name__ == "__main__":
    main()
