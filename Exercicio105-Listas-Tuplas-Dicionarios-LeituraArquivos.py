# Programa para analisar temperaturas registradas em um arquivo

# Construa um programa em Python que leia
# o conteúdo do arquivo banco-temperaturas-julho.txt
# e extraia as seguintes informações:
#
# 1. Quantas linhas o arquivo possui no total?
# 2. Qual é a média dos valores de temperatura?
# 3. Qual é a temperatura mínima e a máxima?
# 4. Considerando a temperatura mínima encontrada,
#    qual foi o primeiro dia e horário
#    em que ela foi registrada?
print("Exercicio105-Listas-Tuplas-Dicionarios-LeituraArquivos")
print("Programa para analisar temperaturas registradas em um arquivo")
temperaturas = []
datas_horarios = []

with open(
    "banco-temperaturas-julho.txt",
    "r",
    encoding="utf-8"
) as arquivo:

    for linha in arquivo:

        linha = linha.strip()

        if linha != "":
            data_horario, temperatura = linha.split("\t")

            datas_horarios.append(data_horario)
            temperaturas.append(float(temperatura))

quantidade_linhas = len(temperaturas)
media = sum(temperaturas) / quantidade_linhas
temperatura_minima = min(temperaturas)
temperatura_maxima = max(temperaturas)

posicao_minima = temperaturas.index(temperatura_minima)
primeiro_registro_minima = datas_horarios[posicao_minima]

print(f"Quantidade total de linhas: {quantidade_linhas}")
print(f"Temperatura média: {media:.2f} °C")
print(f"Temperatura mínima: {temperatura_minima:.2f} °C")
print(f"Temperatura máxima: {temperatura_maxima:.2f} °C")
print(
    f"Primeiro registro da temperatura mínima: "
    f"{primeiro_registro_minima}"
)