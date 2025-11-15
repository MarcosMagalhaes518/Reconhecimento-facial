"""
Script para gerar uma imagem de teste simples
Útil para testar o sistema sem ter fotos reais
"""

import os
from PIL import Image, ImageDraw, ImageFont


def gerar_imagem_teste(nome_pessoa: str, pasta_saida: str = "data/known_faces"):
    """
    Gera uma imagem de teste simples para uma pessoa
    
    Args:
        nome_pessoa: Nome da pessoa para criar a pasta
        pasta_saida: Diretório base onde criar a pasta
    """
    # Criar pasta para a pessoa
    pasta_pessoa = os.path.join(pasta_saida, nome_pessoa)
    os.makedirs(pasta_pessoa, exist_ok=True)
    
    # Criar uma imagem simples com texto
    largura, altura = 400, 400
    imagem = Image.new('RGB', (largura, altura), color='lightblue')
    
    # Adicionar um círculo representando um rosto
    draw = ImageDraw.Draw(imagem)
    
    # Desenhar rosto (círculo)
    centro_x, centro_y = largura // 2, altura // 2
    raio = 100
    draw.ellipse(
        [centro_x - raio, centro_y - raio, centro_x + raio, centro_y + raio],
        fill='peachpuff',
        outline='black',
        width=3
    )
    
    # Desenhar olhos
    olho_offset = 40
    olho_raio = 15
    # Olho esquerdo
    draw.ellipse(
        [centro_x - olho_offset - olho_raio, centro_y - 20 - olho_raio,
         centro_x - olho_offset + olho_raio, centro_y - 20 + olho_raio],
        fill='black'
    )
    # Olho direito
    draw.ellipse(
        [centro_x + olho_offset - olho_raio, centro_y - 20 - olho_raio,
         centro_x + olho_offset + olho_raio, centro_y - 20 + olho_raio],
        fill='black'
    )
    
    # Desenhar nariz
    draw.line(
        [centro_x, centro_y, centro_x, centro_y + 30],
        fill='black',
        width=2
    )
    
    # Desenhar boca (sorriso)
    draw.arc(
        [centro_x - 40, centro_y + 20, centro_x + 40, centro_y + 60],
        start=0,
        end=180,
        fill='black',
        width=3
    )
    
    # Adicionar texto com o nome
    try:
        # Tentar usar uma fonte padrão
        fonte = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24)
    except:
        # Se falhar, usar fonte padrão
        fonte = ImageFont.load_default()
    
    texto = f"Teste: {nome_pessoa}"
    # Calcular posição do texto
    bbox = draw.textbbox((0, 0), texto, font=fonte)
    texto_largura = bbox[2] - bbox[0]
    texto_x = (largura - texto_largura) // 2
    draw.text((texto_x, 20), texto, fill='navy', font=fonte)
    
    # Salvar imagem
    caminho_arquivo = os.path.join(pasta_pessoa, "foto_teste.jpg")
    imagem.save(caminho_arquivo, 'JPEG')
    
    print(f"✓ Imagem de teste criada: {caminho_arquivo}")
    return caminho_arquivo


def main():
    """
    Função principal para gerar imagens de teste
    """
    print("=" * 50)
    print("Gerador de Imagens de Teste")
    print("=" * 50)
    
    # Criar diretório se não existir
    os.makedirs("data/known_faces", exist_ok=True)
    
    # Gerar algumas imagens de teste
    nomes_teste = ["pessoa1", "pessoa2", "pessoa3"]
    
    print("\nGerando imagens de teste...\n")
    
    for nome in nomes_teste:
        gerar_imagem_teste(nome)
    
    print("\n" + "=" * 50)
    print("✓ Imagens de teste geradas com sucesso!")
    print("=" * 50)
    print("\n⚠ NOTA: Estas são apenas imagens de teste simples.")
    print("Para reconhecimento facial real, use fotos reais de pessoas.")


if __name__ == "__main__":
    main()
