from sentence_transformers import SentenceTransformer
import faiss
import json
from datetime import datetime

# from documentos_resumido import documentos
from documentos_completo import documentos


modelo = SentenceTransformer("all-MiniLM-L6-v2")
textos = [doc['conteudo'] for doc in documentos]
vetores = modelo.encode(textos)

index = faiss.IndexFlatL2(vetores.shape[1])
index.add(vetores) # type: ignore
print(datetime.now())
faiss.write_index(index, 'docs.index')
with open('docs.json', 'w') as doc:
    json.dump(documentos, doc)