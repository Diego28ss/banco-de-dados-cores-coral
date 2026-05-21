import os
import csv


def extrair_nomes_das_cores(arquivo_sql):
    print("=== INICIANDO EXTRAÇÃO DEFINITIVA DOS NOMES DAS CORES ===")

    if not os.path.exists(arquivo_sql):
        print(f"❌ Arquivo não encontrado: {arquivo_sql}")
        return

    print("1. Lendo os nomes das Coleções/Leques...")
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
                    dict_leques[dados[0]] = dados[1]  # Associa ID (ex: 26) ao Nome (ex: Acrilico Total)

    print("2. Lendo o Tradutor (tabela 'corcolecao')...")
    lista_cores_finais = []
    lendo_corcolecao = False

    with open(arquivo_sql, 'r', encoding='utf-8', errors='ignore') as f:
        for linha in f:
            if linha.startswith("COPY corcolecao "):
                lendo_corcolecao = True
                continue
            if lendo_corcolecao and linha.strip() == r"\.":
                lendo_corcolecao = False
                break
            if lendo_corcolecao:
                dados = linha.strip().split('\t')

                if len(dados) >= 2:
                    id_colecao = dados[0]
                    nome_da_cor = dados[1]
                    pagina_leque = dados[2] if len(dados) > 2 and dados[2] != r"\N" else "Sem Página"

                    nome_leque = dict_leques.get(id_colecao, f"Coleção ID {id_colecao}")

                    lista_cores_finais.append({
                        'Coleção / Leque': nome_leque,
                        'Nome Comercial da Cor': nome_da_cor,
                        'Página no Leque Físico': pagina_leque
                    })

    print(f"💥 BINGO! Foram extraídos {len(lista_cores_finais)} nomes de cores reais.")

    # Exporta para uma planilha CSV para abrir no Excel
    nome_planilha = "catalogo_nomes_comerciais_coral.csv"
    with open(nome_planilha, 'w', encoding='utf-8-sig', newline='') as f_csv:
        campos = ['Coleção / Leque', 'Nome Comercial da Cor', 'Página no Leque Físico']
        writer = csv.DictWriter(f_csv, fieldnames=campos, delimiter=';')

        writer.writeheader()
        for cor in lista_cores_finais:
            writer.writerow(cor)

    print(f"\n✨ VITÓRIA! O catálogo completo em português foi gerado com sucesso!")
    print(f"👉 Abra o arquivo no Excel: {os.path.abspath(nome_planilha)}")

    print("\nAmostra das cores que você acabou de extrair:")
    print("-" * 80)
    for c in lista_cores_finais[150:160]:  # Mostrando uma amostra aleatória do meio da lista
        print(f"Leque: {c['Coleção / Leque']:<25} | Cor: {c['Nome Comercial da Cor']}")


# --- INSTRUÇÃO ---
caminho_sql = r"C:\Users\adm\PycharmProjects\banco-de-dados-cores-coral\ShotColor\ScriptBanco\ScriptShotcolordb.sql"

extrair_nomes_das_cores(caminho_sql)
