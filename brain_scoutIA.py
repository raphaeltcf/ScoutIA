import os
import json
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
import shutil

VECTOR_SCOUT_DIR = "./vector_scoutIA"

def build_vector_scout(scout_path):
    try:
        if os.path.exists(VECTOR_SCOUT_DIR):
            print("🧹 Limpando banco de vetores antigo...")
            shutil.rmtree(VECTOR_SCOUT_DIR)

        print("🚀 Lendo arquivo JSON e preparando documentos...")
        
        with open(scout_path, 'r', encoding='utf-8') as f:
            noticias = json.load(f)

        documents = []
        for item in noticias:
            # Incluímos mais metadados para a IA ser mais precisa
            doc = Document(
                page_content=item['content'],
                metadata={
                    "title": item.get('title', 'Sem título'), 
                    "url": item.get('url', '#'),
                    "source": item.get('source', 'Desconhecido'),
                    "date": item.get('collected_at', 'Data ignorada')
                }
            )
            documents.append(doc)

        print(f"📄 {len(documents)} notícias carregadas.")

        # Divisão em pedaços (Chunks)
        # 1000 caracteres com 200 de sobreposição é o ideal para notícias esportivas
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        docs = text_splitter.split_documents(documents)
        print(f"✂️ Texto dividido em {len(docs)} pedaços.")

        print("🔢 Gerando vetores (Embeddings) com Ollama... (Isso pode demorar um pouco)")
        embeddings = OllamaEmbeddings(model="nomic-embed-text")
        
        # Criando e persistindo o banco
        db = Chroma.from_documents(
            documents=docs, 
            embedding=embeddings, 
            persist_directory=VECTOR_SCOUT_DIR
        )
        
        print(f"✅ Sucesso! {len(docs)} vetores salvos em: {VECTOR_SCOUT_DIR}")
        return True

    except Exception as e:
        print(f"❌ Erro ao construir o Vector Scout: {e}")
        return None

def main():
    json_path = "noticias_mercado.json"
    
    if not os.path.exists(json_path):
        print(f"⚠️ Erro: O arquivo {json_path} não foi encontrado. Rode o coletor primeiro!")
        return

    if build_vector_scout(json_path):
        # Teste de busca rápida
        embeddings = OllamaEmbeddings(model="nomic-embed-text")
        db = Chroma(persist_directory=VECTOR_SCOUT_DIR, embedding_function=embeddings)
        
        query = "notícias sobre transferências e mercado da bola"
        resultados = db.similarity_search(query, k=3)
        
        print(f"\n🤖 Teste de Busca Semântica (Top 3):")
        for i, doc in enumerate(resultados):
            print(f"{i+1}. [{doc.metadata['source']}] {doc.metadata['title']}")

if __name__ == "__main__":
    main()