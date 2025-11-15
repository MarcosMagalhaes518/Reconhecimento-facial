# Reconhecimento Facial 🔍

Sistema completo de detecção e reconhecimento facial em Python utilizando `face_recognition` e `OpenCV`.

## 📋 Funcionalidades

- **Detecção de Faces**: Identifica e localiza faces em imagens
- **Reconhecimento de Faces**: Compara e identifica pessoas em imagens
- **Reconhecimento em Tempo Real**: Usa webcam para reconhecimento ao vivo
- **Encodings Persistentes**: Salva e carrega encodings faciais
- **Visualização**: Desenha retângulos e nomes sobre faces detectadas

## 🚀 Instalação

### Pré-requisitos

- Python 3.7 ou superior
- pip (gerenciador de pacotes Python)
- Webcam (opcional, para reconhecimento em tempo real)

### Instalando Dependências

```bash
pip install -r requirements.txt
```

**Nota**: Em sistemas Linux, você pode precisar instalar o `cmake` e `dlib`:

```bash
# Ubuntu/Debian
sudo apt-get install cmake
sudo apt-get install python3-dev

# Fedora/CentOS
sudo dnf install cmake
sudo dnf install python3-devel
```

## 📁 Estrutura do Projeto

```
Reconhecimento-facial/
├── src/
│   └── reconhecimento_facial/
│       ├── __init__.py          # Módulo principal
│       ├── detector.py          # Detecção de faces
│       ├── reconhecedor.py      # Reconhecimento de faces
│       └── utils.py             # Funções utilitárias
├── examples/
│   ├── exemplo_basico.py        # Exemplo básico de uso
│   └── exemplo_webcam.py        # Reconhecimento em tempo real
├── data/
│   ├── known_faces/             # Faces conhecidas (para treinamento)
│   └── unknown_faces/           # Faces para reconhecer
├── requirements.txt             # Dependências do projeto
└── README.md                    # Este arquivo
```

## 📖 Como Usar

### 1. Preparar Faces Conhecidas

Organize suas imagens de faces conhecidas em subpastas dentro de `data/known_faces/`:

```
data/known_faces/
├── pessoa1/
│   ├── foto1.jpg
│   └── foto2.jpg
├── pessoa2/
│   ├── foto1.jpg
│   └── foto2.jpg
└── pessoa3/
    └── foto1.jpg
```

**Dicas**:
- Use imagens com boa iluminação
- A face deve estar claramente visível
- Múltiplas fotos da mesma pessoa melhoram a precisão

### 2. Exemplo Básico

```python
from reconhecimento_facial import ReconhecedorFacial, DetectorFacial

# Detecção de faces
detector = DetectorFacial()
localizacoes, imagem = detector.detectar_faces("caminho/para/imagem.jpg")
print(f"{len(localizacoes)} faces detectadas!")

# Reconhecimento de faces
reconhecedor = ReconhecedorFacial()
reconhecedor.carregar_faces_conhecidas("data/known_faces")
resultados = reconhecedor.reconhecer_face("caminho/para/imagem.jpg")

for resultado in resultados:
    print(f"Nome: {resultado['nome']}")
    print(f"Confiança: {resultado['confianca']:.2f}%")
```

### 3. Executar Exemplos

**Exemplo básico** (detecção e reconhecimento em imagens):

```bash
python examples/exemplo_basico.py
```

**Exemplo com webcam** (reconhecimento em tempo real):

```bash
python examples/exemplo_webcam.py
```

Pressione `q` para sair do modo webcam.

## 🔧 API Principal

### DetectorFacial

```python
from reconhecimento_facial import DetectorFacial

detector = DetectorFacial(modelo="hog")  # ou "cnn" para GPU

# Detectar faces
localizacoes, imagem = detector.detectar_faces("imagem.jpg")

# Contar faces
num_faces = detector.contar_faces("imagem.jpg")

# Desenhar retângulos
imagem_anotada = detector.desenhar_retangulos(imagem, localizacoes)
```

### ReconhecedorFacial

```python
from reconhecimento_facial import ReconhecedorFacial

reconhecedor = ReconhecedorFacial()

# Carregar faces conhecidas de um diretório
reconhecedor.carregar_faces_conhecidas("data/known_faces")

# Reconhecer faces em uma imagem
resultados = reconhecedor.reconhecer_face("imagem.jpg", tolerancia=0.6)

# Salvar encodings para uso futuro
reconhecedor.salvar_encodings("encodings.pkl")

# Carregar encodings salvos
reconhecedor.carregar_encodings("encodings.pkl")
```

## ⚙️ Parâmetros

### Modelo de Detecção

- **`hog`**: Rápido, usa CPU (recomendado para a maioria dos casos)
- **`cnn`**: Mais preciso, requer GPU (mais lento na CPU)

### Tolerância de Reconhecimento

- **Padrão**: 0.6
- **Valores menores** (ex: 0.4): Mais restritivo, menos falsos positivos
- **Valores maiores** (ex: 0.7): Mais permissivo, mais matches

## 🎯 Casos de Uso

1. **Controle de Acesso**: Identificação de pessoas em sistemas de segurança
2. **Chamada Automática**: Registro de presença em escolas/empresas
3. **Organização de Fotos**: Agrupar fotos por pessoa
4. **Análise de Vídeos**: Identificar aparições de pessoas em vídeos
5. **Portaria Virtual**: Reconhecimento em tempo real para controle de entrada

## 🛠️ Tecnologias Utilizadas

- **[face_recognition](https://github.com/ageitgey/face_recognition)**: Biblioteca de reconhecimento facial
- **[OpenCV](https://opencv.org/)**: Processamento de imagens e vídeo
- **[dlib](http://dlib.net/)**: Biblioteca de machine learning (usada pelo face_recognition)
- **[NumPy](https://numpy.org/)**: Computação numérica

## ⚡ Performance

Para melhorar a performance:

1. **Use modelo `hog`** para detecção em CPU
2. **Redimensione imagens** grandes antes de processar
3. **Processe apenas alguns frames** em vídeo/webcam
4. **Salve encodings** para evitar reprocessamento

## 🔒 Segurança

- Não armazene encodings faciais sem consentimento
- Implemente políticas de privacidade adequadas
- Use HTTPS ao transmitir dados de reconhecimento facial
- Considere regulamentações locais (LGPD, GDPR, etc.)

## 📝 Licença

Este projeto é de código aberto e está disponível para uso educacional e comercial.

## 🤝 Contribuições

Contribuições são bem-vindas! Sinta-se à vontade para:

- Reportar bugs
- Sugerir novas funcionalidades
- Melhorar a documentação
- Enviar pull requests

## 📧 Contato

Para dúvidas ou sugestões, abra uma issue no GitHub.

---

Desenvolvido com ❤️ usando Python
