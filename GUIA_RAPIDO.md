# Guia Rápido 🚀

## Instalação Rápida

```bash
# 1. Clone o repositório
git clone https://github.com/MarcosMagalhaes518/Reconhecimento-facial.git
cd Reconhecimento-facial

# 2. Instale as dependências
pip install -r requirements.txt

# 3. (Opcional) Instale o pacote
pip install -e .
```

## Uso Básico

### 1. Preparar suas imagens

Crie pastas para cada pessoa em `data/known_faces/`:

```
data/known_faces/
├── joao/
│   ├── foto1.jpg
│   └── foto2.jpg
└── maria/
    └── foto1.jpg
```

### 2. Executar Detecção

```python
from reconhecimento_facial import DetectorFacial

detector = DetectorFacial()
localizacoes, imagem = detector.detectar_faces("sua_imagem.jpg")
print(f"Encontradas {len(localizacoes)} faces!")
```

### 3. Executar Reconhecimento

```python
from reconhecimento_facial import ReconhecedorFacial

reconhecedor = ReconhecedorFacial()
reconhecedor.carregar_faces_conhecidas("data/known_faces")
resultados = reconhecedor.reconhecer_face("sua_imagem.jpg")

for r in resultados:
    print(f"{r['nome']}: {r['confianca']:.1f}%")
```

### 4. Reconhecimento em Tempo Real

```bash
python examples/exemplo_webcam.py
```

Pressione `q` para sair.

## Exemplos Prontos

### Exemplo 1: Detecção e Reconhecimento em Imagens

```bash
# Coloque uma imagem em data/unknown_faces/teste.jpg
python examples/exemplo_basico.py
```

### Exemplo 2: Webcam em Tempo Real

```bash
python examples/exemplo_webcam.py
```

## Dicas Importantes

### ✅ Melhores Práticas

1. **Qualidade das Fotos**: Use fotos com boa iluminação e rosto bem visível
2. **Múltiplas Fotos**: Adicione várias fotos de cada pessoa para melhor precisão
3. **Tolerância**: Ajuste o parâmetro `tolerancia` (0.4-0.7) conforme necessário
4. **Modelo**: Use `hog` para CPU ou `cnn` para GPU

### ⚠️ Problemas Comuns

**Erro: "No module named 'face_recognition'"**
```bash
pip install face_recognition
```

**Erro: "No module named 'cv2'"**
```bash
pip install opencv-python
```

**Erro no Linux: "cmake not found"**
```bash
sudo apt-get install cmake
sudo apt-get install python3-dev
```

**Webcam não funciona**
- Verifique se a webcam está conectada
- Tente trocar o índice: `cv2.VideoCapture(1)` ou `cv2.VideoCapture(2)`

### 🔧 Ajuste de Performance

Para melhorar a velocidade:

```python
# 1. Use modelo HOG (mais rápido)
detector = DetectorFacial(modelo="hog")

# 2. Redimensione imagens grandes
import cv2
imagem = cv2.imread("grande.jpg")
imagem_pequena = cv2.resize(imagem, (0, 0), fx=0.5, fy=0.5)

# 3. Processe menos frames em vídeo
processar_este_frame = (contador_frames % 2 == 0)
```

## Estrutura de Código

### Classe DetectorFacial

```python
detector = DetectorFacial(modelo="hog")

# Detectar faces
localizacoes, imagem = detector.detectar_faces("foto.jpg")

# Contar faces
num_faces = detector.contar_faces("foto.jpg")

# Desenhar retângulos
imagem_anotada = detector.desenhar_retangulos(imagem, localizacoes)
```

### Classe ReconhecedorFacial

```python
reconhecedor = ReconhecedorFacial()

# Carregar faces conhecidas
reconhecedor.carregar_faces_conhecidas("data/known_faces")

# Reconhecer faces
resultados = reconhecedor.reconhecer_face("foto.jpg", tolerancia=0.6)

# Salvar encodings
reconhecedor.salvar_encodings("encodings.pkl")

# Carregar encodings
reconhecedor.carregar_encodings("encodings.pkl")
```

## Segurança e Privacidade

⚠️ **IMPORTANTE**: Este sistema processa dados biométricos. Certifique-se de:

- Obter consentimento antes de processar rostos
- Armazenar dados de forma segura
- Cumprir regulamentações locais (LGPD, GDPR)
- Não compartilhar encodings faciais sem permissão

## Próximos Passos

1. Adicione suas próprias fotos em `data/known_faces/`
2. Teste com diferentes imagens
3. Experimente o modo webcam
4. Ajuste parâmetros para seu caso de uso
5. Integre com seus próprios projetos

## Recursos Adicionais

- [Documentação do face_recognition](https://github.com/ageitgey/face_recognition)
- [Documentação do OpenCV](https://docs.opencv.org/)
- [README principal](README.md) para documentação completa

---

**Problemas?** Abra uma issue no GitHub!
