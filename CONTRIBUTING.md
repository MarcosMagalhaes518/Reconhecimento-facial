# Guia de Contribuição 🤝

Obrigado por considerar contribuir para o projeto de Reconhecimento Facial! Este documento fornece diretrizes para contribuir com o projeto.

## Como Contribuir

### 1. Reportar Bugs 🐛

Se você encontrou um bug, por favor:

1. Verifique se o bug já foi reportado nas [Issues](https://github.com/MarcosMagalhaes518/Reconhecimento-facial/issues)
2. Se não, crie uma nova issue incluindo:
   - Descrição clara do problema
   - Passos para reproduzir
   - Comportamento esperado vs. observado
   - Versão do Python e sistema operacional
   - Mensagens de erro completas

### 2. Sugerir Melhorias 💡

Para sugerir melhorias:

1. Abra uma issue com o prefixo `[FEATURE]`
2. Descreva claramente a funcionalidade desejada
3. Explique o caso de uso
4. Se possível, sugira uma implementação

### 3. Enviar Pull Requests 🔧

#### Processo

1. Faça um fork do repositório
2. Crie uma branch para sua feature: `git checkout -b feature/minha-feature`
3. Faça suas alterações seguindo o estilo do código
4. Teste suas alterações
5. Commit suas mudanças: `git commit -m "Adiciona nova feature"`
6. Push para a branch: `git push origin feature/minha-feature`
7. Abra um Pull Request

#### Diretrizes de Código

- Use nomes descritivos para variáveis e funções
- Adicione docstrings para todas as funções públicas
- Mantenha o código limpo e legível
- Siga as convenções PEP 8 para Python
- Adicione comentários quando necessário

#### Exemplo de Docstring

```python
def minha_funcao(parametro1: str, parametro2: int) -> bool:
    """
    Descrição breve da função
    
    Args:
        parametro1: Descrição do primeiro parâmetro
        parametro2: Descrição do segundo parâmetro
        
    Returns:
        Descrição do retorno
        
    Raises:
        TipoErro: Quando ocorre esta exceção
    """
    # Implementação
    pass
```

### 4. Áreas que Precisam de Ajuda 🎯

- **Documentação**: Melhorar exemplos e tutoriais
- **Testes**: Adicionar testes unitários
- **Performance**: Otimizações de velocidade
- **Recursos**: Novas funcionalidades como:
  - Detecção de emoções
  - Estimativa de idade
  - Reconhecimento de gênero
  - Suporte a múltiplas câmeras
  - API REST
  - Interface gráfica

### 5. Código de Conduta 📜

- Seja respeitoso com outros contribuidores
- Mantenha discussões construtivas
- Aceite críticas de forma profissional
- Foque no que é melhor para o projeto

## Configuração do Ambiente de Desenvolvimento

### 1. Clone o Repositório

```bash
git clone https://github.com/MarcosMagalhaes518/Reconhecimento-facial.git
cd Reconhecimento-facial
```

### 2. Crie um Ambiente Virtual

```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

### 3. Instale as Dependências

```bash
pip install -r requirements.txt
pip install -e .  # Instala o pacote em modo desenvolvimento
```

### 4. Teste Sua Instalação

```bash
python -c "from reconhecimento_facial import ReconhecedorFacial; print('OK')"
```

## Testes

Antes de enviar um Pull Request:

1. Verifique se não há erros de sintaxe:
   ```bash
   python -m py_compile src/reconhecimento_facial/*.py
   ```

2. Teste suas mudanças manualmente:
   ```bash
   python examples/exemplo_basico.py
   ```

3. Certifique-se de que não introduziu vulnerabilidades de segurança

## Perguntas?

Se você tiver dúvidas:

1. Consulte a [documentação](README.md)
2. Procure nas [Issues](https://github.com/MarcosMagalhaes518/Reconhecimento-facial/issues)
3. Abra uma nova issue com suas perguntas

## Agradecimentos 🙏

Obrigado por dedicar seu tempo para melhorar este projeto!

Toda contribuição, grande ou pequena, é valiosa e apreciada.

---

**Feliz codificação! 🚀**
