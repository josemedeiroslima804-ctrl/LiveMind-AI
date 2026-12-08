import csv
import matplotlib.pyplot as plt


horarios = []
audiencia = []
latencia = []
reclamacoes = []


with open("dados_transmissao.csv", encoding="utf-8") as arquivo:
    dados = csv.DictReader(arquivo)

    for linha in dados:
        horarios.append(linha["horario"])
        audiencia.append(int(linha["audiencia"]))
        latencia.append(int(linha["latencia_ms"]))
        reclamacoes.append(int(linha["reclamacoes"]))

plt.figure(figsize=(10, 5))

plt.plot(horarios, reclamacoes, marker="o")

plt.title("Reclamações durante a transmissão")
plt.xlabel("Horário")
plt.ylabel("Quantidade de reclamações")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("reclamacoes.png")

plt.show()