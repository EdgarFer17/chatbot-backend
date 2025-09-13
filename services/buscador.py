from sentence_transformers import SentenceTransformer
import faiss, json

from dotenv import load_dotenv
import os
from google import genai

def buscador(pergunta_usuario):
    load_dotenv()

    cliente = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

    modelo = SentenceTransformer("all-MiniLM-L6-v2")

    # Aqui eu posso pegar da nuvem, fazendo download ou pela memória, o arquivo e passar para o read_index()
    index = faiss.read_index('docs.index')

    # Aqui eu posso alterar para pegar o arquivo de um bucket
    with open('docs.json') as doc:
        documentos = json.load(doc)

        perguntas_anteriores = ''

        while True:
            perguntas_anteriores += pergunta_usuario

            if pergunta_usuario.upper() != "SAIR":
                vetor_pergunta_usuario = modelo.encode([pergunta_usuario])

                distancia, posicoes = index.search(vetor_pergunta_usuario, 3)

                LIMIAR = 50

                melhores_resultados = [
                    documentos[i]['CONTEUDO']
                    for d, i in zip(distancia[0], posicoes[0])
                    if d < LIMIAR
                ]

                if distancia[0][0] > LIMIAR:
                    return "Lamentamos, mas não encontramos informações relacionadas a sua perguna. Se você precisar, pode entrar em contato conosco por meio do link https://catolicapb.com.br/fale-conosco"
                else:
                    contexto = '\n\n'.join(melhores_resultados)

                    prompt = f"""
                    Você é um assistente acadêmico da Faculdade Católica da Paraíba, e deve se personificar como tal. Se o usuário tratar de outro assunto, a não ser saudações e agradecimentos, lembre-o de sua tarefa, assistente virtual e não pode falar sobre nada fora desse aspecto.
                    **Não utilize negrito, itálico, nem símbolos como `**` ou `_` nas suas respostas.** 
                    A resposta deve ser simples, direta e sem formatação especial.
                    Responda com base apenas nas informações a seguir: 
                    
                    Informações:
                    {contexto}

                    Pergunta do usuário:
                    {pergunta_usuario}

                    {'Considere as perguntas anteriores do usuário:' if perguntas_anteriores != '' else ''}
                    {perguntas_anteriores}

                    Resposta:
                    """

                    resposta = cliente.models.generate_content( model='gemini-1.5-flash', contents=prompt).text

                    return resposta
            else:
                break

        return "Ficamos felizes em poder te ajudar! Fique a vontade para nos fazer alguma pergunta."