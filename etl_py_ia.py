#importando bibliotecas
import csv
import google.genai as genai

# Coloque sua chave aqui
API_KEY = ""

# Inicializa o cliente
client = genai.Client(api_key=API_KEY)

# Caminho do arquivo CSV
dados_csv = "dados2.csv"


# Ler todo o conteúdo do CSV
with open(dados_csv,"r", newline="", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)
    linhas = list(leitor)  # Converte em lista para poder modificar
    campos = leitor.fieldnames #comverte os nomes dos campos em lista



# Percorre a lista e atualiza a mensagem
for linha in linhas:
    # Faz a requisição ao modelo usando o nome do usuario linha['nome']
    prompt = (f"Crie uma unica frase motivacionail e original sobre investimento financeiro pessoal,endereçado a {linha['nome']}, que transmitam disciplina, paciência e visão de longo prazo. A frase deve ser curta, impactante e fácil de lembrar, incentivando o leitor a poupar, investir e manter o foco em seus objetivos financeiros. Use uma linguagem positiva, inspiradora e acessível, evitando termos técnicos excessivos.")
    resposta = client.models.generate_content(
        model="gemini-flash-latest",
        contents=prompt
    )
    #altera a mensagem com a resposta do modelo
    linha["mensagem"] = resposta.text

# Gravar de volta no mesmo arquivo
with open(dados_csv, mode="w", newline="", encoding="utf-8") as arquivo:
    atualizar = csv.DictWriter(arquivo, fieldnames=campos)
    atualizar.writeheader()
    atualizar.writerows(linhas)

print("Mensagens atualizadas com sucesso!")
