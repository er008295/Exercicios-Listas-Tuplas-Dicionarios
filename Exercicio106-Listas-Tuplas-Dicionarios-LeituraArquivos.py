# Programa para analisar as temperaturas de uma data

# Partindo da questão 105, construa um algoritmo
# que solicite ao usuário uma data no formato:
# aaaa-mm-dd
#
# Considerando os dados existentes no arquivo
# banco-temperaturas-julho.txt, apresente:
#
# - A temperatura mínima registrada no dia
# - A temperatura máxima registrada no dia
# - A amplitude térmica do dia
#
# Amplitude térmica =
# temperatura máxima - temperatura mínima
#
# Caso a data não esteja presente no arquivo,
# informe isso ao usuário.

print("Exercicio106-Listas-Tuplas-Dicionarios-LeituraArquivos")
print("Programa para analisar as temperaturas de uma data")
data_procurada = input("Digite uma data no formato aaaa-mm-dd: ")

temperaturas = []

with open(
    "banco-temperaturas-julho.txt",
    "r",
    encoding="utf-8"
) as arquivo:

    for linha in arquivo:

        linha = linha.strip()

        if linha != "":
            data_horario, temperatura = linha.split("\t")

            data = data_horario[:10]

            if data == data_procurada:
                temperaturas.append(float(temperatura))

if len(temperaturas) > 0:

    temperatura_minima = min(temperaturas)
    temperatura_maxima = max(temperaturas)

    amplitude_termica = (
        temperatura_maxima - temperatura_minima
    )

    print(f"\nData analisada: {data_procurada}")
    print(f"Temperatura mínima: {temperatura_minima:.2f} °C")
    print(f"Temperatura máxima: {temperatura_maxima:.2f} °C")
    print(f"Amplitude térmica: {amplitude_termica:.2f} °C")

else:

    print(
        f"A data {data_procurada} "
        f"não está presente no arquivo."
    )