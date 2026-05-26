import random

# Palavras separadas por categorias
categorias = {
    "Tecnologia": [
        "python",
        "software",
        "internet",
        "computador",
        "algoritmo"
    ],

    "Jogos": [
        "minecraft",
        "pokemon",
        "zelda",
        "roblox",
        "fortnite"
    ]
}

# Desenhos da forca
forca = [
    """
     -----
     |   |
         |
         |
         |
         |
    =========
    """,

    """
     -----
     |   |
     O   |
         |
         |
         |
    =========
    """,

    """
     -----
     |   |
     O   |
     |   |
         |
         |
    =========
    """,

    """
     -----
     |   |
     O   |
    /|   |
         |
         |
    =========
    """,

    """
     -----
     |   |
     O   |
    /|\\  |
         |
         |
    =========
    """,

    """
     -----
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========
    """,

    """
     -----
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    =========
    """
]

def escolher_palavra():
    """Escolhe uma categoria e uma palavra."""
    tema = random.choice(list(categorias.keys()))
    palavra = random.choice(categorias[tema])

    return tema, palavra


def mostrar_palavra(palavra, letras_acertadas):
    """Mostra a palavra escondida."""
    resultado = ""

    for letra in palavra:
        if letra in letras_acertadas:
            resultado += letra + " "
        else:
            resultado += "_ "

    return resultado


def jogar():

    tema, palavra_secreta = escolher_palavra()

    letras_acertadas = []
    letras_tentadas = []

    vidas = 6
    pontos = 0

    print("=" * 40)
    print("         JOGO DA FORCA")
    print("=" * 40)

    print("Tema:", tema)
    print("Você tem", vidas, "vidas.")
    print()

    while vidas > 0:

        print(forca[6 - vidas])

        print("Palavra:", mostrar_palavra(
            palavra_secreta,
            letras_acertadas
        ))

        print("Letras tentadas:", letras_tentadas)
        print("Vidas:", vidas)
        print("Pontos:", pontos)

        print("-" * 40)

        letra = input("Digite uma letra: ").lower()

        # Validação
        if len(letra) != 1:
            print("Digite apenas UMA letra.\n")
            continue

        if not letra.isalpha():
            print("Digite apenas letras.\n")
            continue

        if letra in letras_tentadas:
            print("Você já tentou essa letra.\n")
            continue

        letras_tentadas.append(letra)

        # Verifica se acertou
        if letra in palavra_secreta:

            print("Boa! Você acertou.\n")

            if letra not in letras_acertadas:
                letras_acertadas.append(letra)

            pontos += 10

        else:
            print("Ops! Você errou.\n")

            vidas -= 1
            pontos -= 2

        # Verifica vitória
        if all(
            letra in letras_acertadas
            for letra in palavra_secreta
        ):

            print("=" * 40)
            print("PARABÉNS! VOCÊ VENCEU!")
            print("A palavra era:", palavra_secreta)
            print("Pontuação final:", pontos)
            print("=" * 40)

            break

    # Derrota
    if vidas == 0:

        print(forca[6])

        print("=" * 40)
        print("FIM DE JOGO!")
        print("A palavra era:", palavra_secreta)
        print("Pontuação final:", pontos)
        print("=" * 40)


# ============================================================
# LOOP PRINCIPAL
# ============================================================

while True:

    jogar()

    resposta = input("\nDeseja jogar novamente? (s/n): ").lower()

    if resposta != "s":
        print("Obrigado por jogar!")
        break