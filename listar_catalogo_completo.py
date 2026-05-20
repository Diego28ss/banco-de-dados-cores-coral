import os
import csv


def extrair_todas_as_colunas_de_cores(arquivo_sql):
    if not os.path.exists(arquivo_sql):
        print(f"Erro: O arquivo {arquivo_sql} não foi encontrado.")
        return

    print("1. Lendo os nomes dos Leques/Coleções...")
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
                    dict_leques[dados[0]] = dados[1]

    print("2. Analisando a tabela 'corespadrao' de forma expandida...")
    lista_cores = []
    lendo_cores = False

    with open(arquivo_sql, 'r', encoding='utf-8', errors='ignore') as f:
        for linha in f:
            if linha.startswith("COPY corespadrao "):
                lendo_cores = True
                continue
            if lendo_cores and linha.strip() == r"\.":
                lendo_cores = False
                break
            if lendo_cores:
                dados = linha.strip().split('\t')

                if len(dados) >= 2:
                    id_cor = dados[0]
                    codigo_tecnico = dados[1]

                    # Vamos capturar dinamicamente o resto das colunas textuais para encontrar o nome
                    descricao_1 = dados[2] if len(dados) > 2 else ""
                    descricao_2 = dados[3] if len(dados) > 3 else ""
                    id_leque = dados[4] if len(dados) > 4 else ""

                    # Se o ID do leque não estiver na posição 4, tentamos mapear o leque correto
                    nome_leque = "Não Identificado"
                    for d in dados[3:]:  # Procura qual elemento corresponde a um ID de leque válido
                        if d in dict_leques:
                            nome_leque = dict_leques[d]
                            id_leque = d
                            break

                    if nome_leque == "Não Identificado" and id_leque in dict_leques:
                        nome_leque = dict_leques[id_leque]

                    # Junta as descrições encontradas para garantir que o nome comercial não se perde
                    lista_cores.append({
                        'ID': id_cor,
                        'Código Técnico': codigo_tecnico,
                        'Código Alfanumérico': descricao_1,
                        'Nome Comercial / Outro Dado': descricao_2,
                        'Coleção do Leque': nome_leque
                    })

    print(f"💥 Sucesso! {len(lista_cores)} registros processados.")

    # Exporta para uma planilha CSV mais completa
    nome_planilha = "catalogo_expandido_cores.csv"
    with open(nome_planilha, 'w', encoding='utf-8-sig', newline='') as f_csv:
        campos = ['ID', 'Código Técnico', 'Código Alfanumérico', 'Nome Comercial / Outro Dado', 'Coleção do Leque']
        writer = csv.DictWriter(f_csv, fieldnames=campos, delimiter=';')

        writer.writeheader()
        for cor in lista_cores:
            writer.writerow(cor)

    print(f"\n✨ Arquivo completo gerado com sucesso!")
    print(f"👉 Abra o arquivo no Excel: {os.path.abspath(nome_planilha)}")
    print("\nMostrando uma amostra das primeiras linhas corrigidas no terminal:")
    print("-" * 90)
    for cor in lista_cores[:15]:
        print(
            f"ID: {cor['ID']} | Cód: {cor['Código Técnico']} | Ref: {cor['Código Alfanumérico']} | Nome/Extra: {cor['Nome Comercial / Outro Dado']} | Leque: {cor['Coleção do Leque']}")


# Executa o novo mapeamento
extrair_todas_as_colunas_de_cores("ScriptShotcolordb.sql")
