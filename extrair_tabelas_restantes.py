import os
import csv


def extrair_tabela(arquivo_sql, nome_tabela, indices_desejados, nomes_colunas, nome_arquivo_saida):
    print(f"Extraindo tabela: {nome_tabela} -> {nome_arquivo_saida}")

    registros = []
    lendo = False

    with open(arquivo_sql, 'r', encoding='utf-8', errors='ignore') as f:
        for linha in f:
            if linha.startswith(f"COPY {nome_tabela} "):
                lendo = True
                continue
            if lendo and linha.strip() == r"\.":
                break
            if lendo:
                dados = linha.strip().split('\t')

                # Verifica se a linha tem o tamanho mínimo necessário
                if len(dados) > max(indices_desejados):
                    registro_filtrado = {}
                    for i, idx in enumerate(indices_desejados):
                        registro_filtrado[nomes_colunas[i]] = dados[idx].strip()
                    registros.append(registro_filtrado)

    # Salva no arquivo CSV
    with open(nome_arquivo_saida, 'w', encoding='utf-8-sig', newline='') as f_csv:
        writer = csv.DictWriter(f_csv, fieldnames=nomes_colunas, delimiter=';')
        writer.writeheader()
        writer.writerows(registros)

    print(f" ✅ {len(registros)} linhas salvas!\n")


def executar_extracao_completa(arquivo_sql):
    if not os.path.exists(arquivo_sql):
        print(f"❌ Arquivo não encontrado: {arquivo_sql}")
        return

    print("=== INICIANDO A EXTRAÇÃO DAS TABELAS RESTANTES ===\n")

    # 1. Extrair Linhas de Produto
    # Estrutura SQL: (id_linha, descr, ...)
    extrair_tabela(
        arquivo_sql, "linha",
        indices_desejados=[0, 1],
        nomes_colunas=['ID Linha', 'Nome do Produto'],
        nome_arquivo_saida="banco_novo_sistema_linhas.csv"
    )

    # 2. Extrair Embalagens (Tamanhos)
    # Estrutura SQL: (id_emb, descr, ...)
    extrair_tabela(
        arquivo_sql, "embalagens",
        indices_desejados=[0, 1],
        nomes_colunas=['ID Embalagem', 'Tamanho'],
        nome_arquivo_saida="banco_novo_sistema_embalagens.csv"
    )

    # 3. Extrair Bases
    # Estrutura SQL: (id_base, id_produto, descr, ...) - Sabemos do motor que o nome costuma estar no índice 2
    extrair_tabela(
        arquivo_sql, "bases",
        indices_desejados=[0, 2],
        nomes_colunas=['ID Base', 'Nome da Base'],
        nome_arquivo_saida="banco_novo_sistema_bases.csv"
    )

    # 4. Extrair Fórmulas Mestre (A tabela mais importante)
    # Estrutura SQL: (id_formula, cor_id, formula, data_cad, data_alt, obs, tag, baixa_cobertura, id_base, id_emb, id_linha, ...)
    extrair_tabela(
        arquivo_sql, "frmpadrao",
        indices_desejados=[0, 1, 10, 8, 9, 2],
        nomes_colunas=['ID Receita', 'Código da Cor', 'ID Linha', 'ID Base', 'ID Embalagem', 'Dosagem (Corante,Qtd)'],
        nome_arquivo_saida="banco_novo_sistema_formulas.csv"
    )

    print("🎉 PRONTO! Todas as 4 tabelas auxiliares foram geradas com sucesso.")
    print("Agora sim você tem todas as tabelas completas para o seu banco de dados!")


# --- INSTRUÇÃO ---
caminho_sql = r"C:\Users\adm\PycharmProjects\banco-de-dados-cores-coral\ShotColor\ScriptBanco\ScriptShotcolordb.sql"
executar_extracao_completa(caminho_sql)
