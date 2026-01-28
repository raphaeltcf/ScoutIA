# 🤖⚽ ScoutAI - Assistente de Mercado da Bola

ScoutAI é um chatbot inteligente especializado em notícias de transferências e mercado da bola do futebol brasileiro. Utilizando técnicas de RAG (Retrieval Augmented Generation), o sistema coleta notícias dos principais portais esportivos e responde perguntas baseadas em informações reais e atualizadas.

## 📋 Índice

- [Características](#-características)
- [Tecnologias Utilizadas](#-tecnologias-utilizadas)
- [Pré-requisitos](#-pré-requisitos)
- [Instalação](#-instalação)
- [Como Usar](#-como-usar)
- [Estrutura do Projeto](#-estrutura-do-projeto)
- [Como Funciona](#-como-funciona)
- [Exemplos de Uso](#-exemplos-de-uso)

## ✨ Características

- 🔍 **Coleta Automatizada**: Scraping de notícias dos portais GE, UOL Esporte e ESPN Brasil
- 🧠 **Busca Semântica**: Utiliza embeddings para encontrar notícias relevantes
- 💬 **Chat Interativo**: Interface de conversação natural em português
- 📰 **Citação de Fontes**: Sempre referencia o título da notícia e o portal de origem
- 🎯 **Contexto Especializado**: Focado em mercado da bola e transferências de jogadores

## 🛠️ Tecnologias Utilizadas

- **Python 3.x**
- **LangChain**: Framework para aplicações LLM
- **Ollama**: Execução local de modelos de linguagem
  - Modelo: Llama 3.1
  - Embeddings: nomic-embed-text
- **ChromaDB**: Banco de dados vetorial
- **Playwright**: Web scraping dinâmico

## 📦 Pré-requisitos

1. **Python 3.8+** instalado
2. **Ollama** instalado e configurado ([Download aqui](https://ollama.ai))
3. Modelos do Ollama baixados:
   ```bash
   ollama pull llama3.1
   ollama pull nomic-embed-text
   ```

## 🚀 Instalação

1. Clone o repositório:
   ```bash
   git clone <url-do-repositorio>
   cd scoutIA
   ```

2. Instale as dependências Python:
   ```bash
   pip install langchain-ollama langchain-chroma langchain-core playwright
   ```

3. Instale os navegadores do Playwright:
   ```bash
   playwright install chromium
   ```

## 💡 Como Usar

O ScoutAI funciona em 3 etapas:

### 1️⃣ Coletar Notícias

Execute o coletor para buscar as últimas notícias dos portais:

```bash
python colector.py
```

Este script irá:
- Acessar GE Globo, UOL Esporte e ESPN Brasil
- Coletar as 5 principais notícias de cada portal
- Salvar em `noticias_mercado.json`

### 2️⃣ Processar e Criar o Banco de Vetores

Execute o brain para processar as notícias e criar o banco de vetores:

```bash
python brain_scoutIA.py
```

Este script irá:
- Ler o arquivo `noticias_mercado.json`
- Dividir as notícias em chunks (pedaços)
- Gerar embeddings com o modelo nomic-embed-text
- Criar o banco de vetores em `./vector_scoutIA`

### 3️⃣ Conversar com o ScoutAI

Inicie o chat interativo:

```bash
python chat_scoutIA.py
```

Agora você pode fazer perguntas sobre mercado da bola!

## 📁 Estrutura do Projeto

```
scoutIA/
│
├── colector.py              # Coleta notícias dos portais esportivos
├── brain_scoutIA.py         # Processa notícias e cria banco de vetores
├── chat_scoutIA.py          # Interface de chat com o usuário
│
├── noticias_mercado.json    # Notícias coletadas (gerado automaticamente)
└── vector_scoutIA/          # Banco de vetores ChromaDB (gerado automaticamente)
```

## 🔧 Como Funciona

### Coleta de Dados (colector.py)
- Usa **Playwright** para navegar nos portais esportivos
- Extrai título, URL, conteúdo e fonte de cada notícia
- Suporta navegação dinâmica e conteúdo carregado via JavaScript
- Salva as notícias em formato JSON

### Processamento (brain_scoutIA.py)
- Carrega as notícias do JSON
- Divide textos longos em chunks de 1000 caracteres (com overlap de 200)
- Gera embeddings usando o modelo `nomic-embed-text` do Ollama
- Armazena no ChromaDB para busca semântica eficiente

### Chat (chat_scoutIA.py)
- Recebe a pergunta do usuário
- Busca as 3 notícias mais relevantes usando busca semântica
- Envia o contexto relevante para o **Llama 3.1**
- Gera resposta contextualizada citando fontes
- Retorna informação precisa ao usuário

## 💬 Exemplos de Uso

```
⚽ Você: Quais são as últimas notícias sobre o Flamengo?

🤖 ScoutAI: Segundo notícia do portal GE Globo, o Flamengo selou a venda 
de Juninho para o Pumas do México por 5 milhões de euros...
------------------------------

⚽ Você: O Corinthians fez alguma contratação recente?

🤖 ScoutAI: De acordo com notícia do UOL, o Corinthians está mirando a 
contratação do zagueiro Dantas, do Novorizontino...
------------------------------

⚽ Você: sair
```

## ⚙️ Configurações

Você pode ajustar as seguintes configurações em cada arquivo:

**chat_scoutIA.py:**
- `MODEL_NAME`: Modelo do Ollama (padrão: llama3.1)
- `temperature`: Criatividade do modelo (padrão: 0.2)
- `k`: Número de notícias recuperadas (padrão: 3)

**brain_scoutIA.py:**
- `chunk_size`: Tamanho dos chunks (padrão: 1000)
- `chunk_overlap`: Sobreposição entre chunks (padrão: 200)

**colector.py:**
- Número de notícias por portal (padrão: 5)
- `headless`: Executar navegador invisível (padrão: False)

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para:
- Reportar bugs
- Sugerir novas funcionalidades
- Adicionar novos portais de notícias
- Melhorar a documentação

## 📝 Notas

- O modelo Llama 3.1 roda localmente via Ollama, garantindo privacidade
- A primeira execução do `brain_scoutIA.py` pode demorar (geração de embeddings)
- Recomenda-se atualizar as notícias periodicamente (re-executar colector.py)
- Para Windows, o código já inclui configurações UTF-8 para o console

## 📄 Licença

Este projeto é de código aberto e está disponível para uso educacional e pessoal.

---

**Desenvolvido com ⚽ para amantes de futebol e tecnologia**
