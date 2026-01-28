# -*- coding: utf-8 -*-
import sys
import io

# Configurar encoding UTF-8 para o console do Windows
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# 1. Configurações Iniciais
VECTOR_DIR = "./vector_scoutIA"
MODEL_NAME = "llama3.1" # Certifique-se de ter o llama3.1 no Ollama

def start_chat():
    print("🤖 ScoutAI carregando... (Conectando ao cérebro)")

    # 2. Carregar os Embeddings e o Banco de Vetores
    embeddings = OllamaEmbeddings(model="nomic-embed-text")
    db = Chroma(persist_directory=VECTOR_DIR, embedding_function=embeddings)

    # 3. Configurar o Modelo (Llama 3.1)
    llm = ChatOllama(model=MODEL_NAME, temperature=0.2)

    # 4. Criar o Prompt do Sistema (A "Personalidade")
    system_prompt = (
        "Você é o ScoutAI, um especialista em mercado da bola e transferências de futebol."
        "\n\n"
        "Use os seguintes pedaços de notícias recuperadas para responder à pergunta do usuário."
        "Se você não souber a resposta com base apenas no contexto fornecido, diga que 'Ainda não recebi atualizações sobre isso nos portais monitorados'."
        "\n\n"
        "Ao responder, cite sempre o título da notícia e a fonte (GE, UOL ou ESPN)."
        "\n\n"
        "Contexto: {context}"
    )

    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "{input}"),
    ])

    # 5. Criar a Corrente de Recuperação
    # O retriever busca as top 3 notícias mais parecidas com a pergunta
    retriever = db.as_retriever(search_kwargs={"k": 3})
    
    # Função para formatar os documentos recuperados
    def format_docs(docs):
        return "\n\n".join([f"Título: {doc.metadata.get('title', 'Sem título')}\nFonte: {doc.metadata.get('source', 'Desconhecida')}\nConteúdo: {doc.page_content}" for doc in docs])
    
    # Criar a chain usando LCEL (LangChain Expression Language)
    rag_chain = (
        {"context": retriever | format_docs, "input": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    print("✅ Sistema pronto! Pode perguntar sobre jogadores ou clubes.")
    print("(Digite 'sair' para encerrar)\n")

    while True:
        query = input("⚽ Você: ")
        
        if query.lower() in ["sair", "exit", "quit"]:
            break

        print("🔍 ScoutAI pensando...")
        
        try:
            # Executa a busca e gera a resposta
            response = rag_chain.invoke(query)
            
            print(f"\n🤖 ScoutAI: {response}")
            print("-" * 30)
            
        except Exception as e:
            print(f"❌ Erro ao processar resposta: {e}")

if __name__ == "__main__":
    start_chat()