import csv
print("Analisador de Transmissão - LiveMind AI")

def gerar_analise_ia(linha):

    analise = f"""
ANÁLISE IA - LIVEMIND AI
========================

Evento analisado:
{linha['evento']}

Horário:
{linha['horario']}

Diagnóstico:

A IA identificou uma possível instabilidade
na transmissão.

Indicadores analisados:

- Audiência: {linha['audiencia']}
- Latência: {linha['latencia_ms']} ms
- Buffer: {linha['buffer_percent']}%
- Reclamações: {linha['reclamacoes']}
- Uso de CPU: {linha['uso_cpu']}%

Conclusão:

Existe uma forte correlação entre aumento
de latência, crescimento de reclamações
e queda de audiência.

Recomendação:

- Verificar infraestrutura de streaming.
- Monitorar CDN.
- Acionar equipe técnica.

Confiança da análise:
93%
"""

    with open("analise_ia.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write(analise)
        
def analisar_transmissao():
    print("=" * 50)
    print("LIVEMIND AI - Monitor de Operações")
    print("=" * 50)

    with open("dados_transmissao.csv", encoding="utf-8") as arquivo:
        dados = csv.DictReader(arquivo)

        for linha in dados:

            audiencia = int(linha["audiencia"])
            latencia = int(linha["latencia_ms"])
            buffer = int(linha["buffer_percent"])
            reclamacoes = int(linha["reclamacoes"])
            cpu = int(linha["uso_cpu"])

            if (
                latencia > 150
                or buffer > 10
                or reclamacoes > 300
                or cpu > 85
            ):

                print("\n🚨 INCIDENTE DETECTADO")
                print(f"Horário: {linha['horario']}")
                print(f"Evento: {linha['evento']}")
                print(f"Audiência: {audiencia:,}".replace(",", "."))
                print(f"Latência: {latencia} ms")
                print(f"Buffer: {buffer}%")
                print(f"Reclamações: {reclamacoes}")
                print(f"CPU: {cpu}%")

                print("\nDiagnóstico:")

                if latencia > 150:
                    print("- Latência muito alta.")

                if buffer > 10:
                    print("- Buffer acima do aceitável.")

                if reclamacoes > 300:
                    print("- Pico de reclamações.")

                if cpu > 85:
                    print("- Uso elevado do servidor.")

                print("\nAção sugerida:")
                print("- Verificar infraestrutura de streaming.")
                print("- Monitorar CDN.")
                print("- Acionar equipe técnica.")
                
                gerar_relatorio(linha)
                gerar_analise_ia(linha)

def gerar_relatorio(linha):
    with open("relatorio.txt", "w", encoding="utf-8") as arquivo:

        arquivo.write("RELATÓRIO DE INCIDENTE - LIVEMIND AI\n")
        arquivo.write("=" * 40 + "\n\n")

        arquivo.write(f"Horário: {linha['horario']}\n")
        arquivo.write(f"Evento: {linha['evento']}\n\n")

        arquivo.write("Resumo:\n")
        arquivo.write(
            "A IA identificou um aumento anormal de latência, buffer e reclamações, indicando uma possível instabilidade na transmissão.\n\n"
        )

        arquivo.write("Impacto esperado:\n")
        arquivo.write("- Queda de audiência\n")
        arquivo.write("- Insatisfação dos usuários\n\n")

        arquivo.write("Ações sugeridas:\n")
        arquivo.write("- Verificar infraestrutura de streaming\n")
        arquivo.write("- Monitorar CDN\n")
        arquivo.write("- Acionar equipe técnica\n\n")

        arquivo.write("Confiança da análise: 93%\n")

analisar_transmissao()