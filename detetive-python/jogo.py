"""Detetive de Python: automatize a contagem das pistas.

O aluno completa a função contar_pistas e o programa confere o resultado.
Conceitos: função, dicionário, laço for, split.
"""

PISTAS = [
    "Bruno foi visto no corredor às 18:20",
    "Ana saiu da biblioteca às 17:40",
    "Bruno entrou no laboratório às 18:35",
    "Carla estava na sala dos professores",
    "Bruno carregava uma mochila azul",
]


def contar_pistas(pistas):
    """Conte quantas vezes cada nome aparece no começo das pistas.

    TODO (aluno): crie um dicionário vazio, percorra as pistas,
    pegue a primeira palavra de cada uma e some 1 no dicionário.
    """
    contagem = {}
    for pista in pistas:
        nome = pista.split()[0]
        contagem[nome] = contagem.get(nome, 0) + 1
    return contagem


def main():
    print("Pistas coletadas:")
    for pista in PISTAS:
        print(" -", pista)
    contagem = contar_pistas(PISTAS)
    print("\nContagem automática:", contagem)
    mais_citado = max(contagem, key=contagem.get)
    print(f"\nQuem aparece em mais pistas? {mais_citado}, com {contagem[mais_citado]} pistas.")
    print("Desafio: apague o corpo da função contar_pistas e reescreva do seu jeito.")


if __name__ == "__main__":
    main()
