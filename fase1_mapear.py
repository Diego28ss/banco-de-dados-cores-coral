import os
from collections import Counter


def mapear_ficheiros(pasta):
    print(f"=== INICIANDO MAPEAMENTO DA PASTA: {pasta} ===")

    if not os.path.exists(pasta):
        print("❌ Erro: A pasta especificada não existe.")
        print(
            r"Por favor, verifique se o caminho 'C:\Users\adm\PycharmProjects\banco-de-dados-cores-coral\ShotColor' está correto.")
        return

    extensoes = []
    total_ficheiros = 0

    # Percorre todas as pastas e subpastas do programa
    for raiz, diretorios, ficheiros in os.walk(pasta):
        for ficheiro in ficheiros:
            total_ficheiros += 1
            # Separa o nome do ficheiro da sua extensão
            _, extensao = os.path.splitext(ficheiro)
            # Guarda a extensão em minúsculas
            extensoes.append(extensao.lower() if extensao else '[Sem extensão]')

    # Conta a quantidade de cada tipo de extensão
    contagem = Counter(extensoes)

    print(f"\n📊 Total de ficheiros encontrados: {total_ficheiros}")
    print("\n📂 Tipos de ficheiros (extensões) presentes na pasta:")
    print("-" * 50)

    # Ordena as extensões por quantidade
    for ext, qtd in contagem.most_common():
        print(f"🔹 {ext}: {qtd} ficheiro(s)")

    print("-" * 50)


# --- INSTRUÇÃO ---
# O "r" antes das aspas é obrigatório no Windows para evitar o erro do \U
pasta_do_programa = r"C:\Users\adm\PycharmProjects\banco-de-dados-cores-coral\ShotColor"

mapear_ficheiros(pasta_do_programa)
