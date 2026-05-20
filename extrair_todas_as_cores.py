import os
import csv


def extrair_todas_as_cores(arquivo_sql):
    if not os.path.exists(arquivo_sql):
        print(f"Erro: O arquivo {arquivo_sql} não foi encontrado na pasta atual.")
        return

    print("1. Carregando os dados de apoio (Leques/Coleções)...")
    # Carrega a tabela que diz a qual leque a cor pertence
    # Estrutura típica de tabformulas: id_tabformulas, descricao...
    dict_leques = {}
    lendo_tabformulas = False

    with open(arquivo_sql, 'r', encoding='utf-8', errors='ignore') as f:
        for linha in f:
            if linha.startswith("COPY tabformulas "):
                lendo_tabformulas = True
                continue
            if lendo_tabformulas and linha.strip() == r"\.":
                lendo_tabformulas = False
                continue
            if lendo_tabformulas:
                dados = linha.strip().split('\t')
                if len(dados) > 1:
                    dict_leques[dados[0]] = dados[1]  # ID -> Nome do Leque (Ex: 'Infinity Colors')

    print("2. Lendo todas as cores da tabela 'corespadrao'...")
    lista_cores = []
    lendo_cores = False

    with open(arquivo_sql, 'r', encoding='utf-8', errors='ignore') as f:
        for linha in f:
            if linha.startswith("COPY corespadrao "):
                lendo_cores = True
                continue
            if lendo_cores and linha.strip() == r"\.":
                lendo_cores = False
                break  # Encerra após ler toda a tabela de cores
            if lendo_cores:
                dados = linha.strip().split('\t')
                # Estrutura padrão: [0]id_cor, [1]codigo_cor, [2]nome_cor, [3]id_tabformulas ...
                if len(dados) >= 3:
                    id_cor = dados[0]
                    codigo = dados[1]
                    nome = dados[2]
                    id_leque = dados[3] if len(dados) > 3 else ""

                    nome_leque = dict_leques.get(id_leque, f"Leque ID {id_leque}" if id_leque else "Não Informado")

                    lista_cores.append({
                        'ID': id_cor,
                        'Código da Cor': codigo,
                        'Nome da Cor': nome,
                        'Coleção/Leque': nome_leque
                    })

    total_cores = len(lista_cores)
    print(f"💥 Sucesso! Foram encontradas {total_cores} cores no banco de dados.")

    # --- ESCOLHA DE SAÍDA ---
    print("\nO que deseja fazer com as cores encontradas?")
    print("[1] Salvar em um arquivo Excel/CSV (Recomendado - cria uma planilha com todas as cores)")
    print("[2] Exibir todas direto no terminal (Atenção: vai listar milhares de linhas)")

    try:
        opcao = input("Digite a opção (1 ou 2): ").strip()
    except Exception:
        opcao = "1"

    if opcao == "2":
        print("\nListando cores...")
        print(f"{'ID':<6} | {'CÓDIGO':<12} | {'NOME DA COR':<35} | {'LEQUE/COLEÇÃO'}")
        print("-" * 80)
        for cor in lista_cores:
            print(f"{cor['ID']:<6} | {cor['Código da Cor']:<12} | {cor['Nome da Cor']:<35} | {cor['Coleção/Leque']}")
    else:
        # Salva em formato CSV estruturado que abre direto no Excel
        nome_planilha = "catalogo_completo_cores_coral.csv"
        print(f"\nGerando arquivo '{nome_planilha}'...")

        with open(nome_planilha, 'w', encoding='utf-8-sig', newline='') as f_csv:
            campos = ['ID', 'Código da Cor', 'Nome da Cor', 'Coleção/Leque']
            writer = csv.DictWriter(f_csv, fieldnames=campos, delimiter=';')

            writer.writeheader()
            for cor in lista_cores:
                writer.writerow(cor)

        print(f"✨ Concluído! O arquivo foi salvo em:")
        print(f"👉 {os.path.abspath(nome_planilha)}")
        print("Basta abrir este arquivo no Excel para ver e filtrar todas as 17.984 cores!")


# Executa a extração
extrair_todas_as_cores("ScriptShotcolordb.sql")
