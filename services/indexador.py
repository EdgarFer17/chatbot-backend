from sentence_transformers import SentenceTransformer
import faiss
import json
from services.texto import pega_todos_textos


def indexador():
    # from documentos_completo import documentos

    documentos = pega_todos_textos()

    modelo = SentenceTransformer("all-MiniLM-L6-v2")
    textos = [doc['CONTEUDO'] for doc in documentos]
    vetores = modelo.encode(textos)

    index = faiss.IndexFlatL2(vetores.shape[1])
    index.add(vetores) # type: ignore

    # Aqui deve-se salvar o arquivo index na nuvem
    faiss.write_index(index, 'docs.index')
    # faiss.serialize_index(index)

    # Ao invés disso, o arquivo json pode ser modificado e salvo direto na nuvem
    with open('docs.json', 'w') as doc:
        json.dump(documentos, doc)