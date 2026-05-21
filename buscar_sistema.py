import os
import re


def carregar_tabela_sql(arquivo_sql, tabela_alvo):
    registros = []
    if not os.path.exists(arquivo_sql):
        return registros

    lendo_copia = False
    with open(arquivo_sql, 'r', encoding='utf-8', errors='ignore') as f:
        for linha in f:
            if linha.startswith(f"COPY {tabela_alvo} "):
                lendo_copia = True
                continue
            if lendo_copia and linha.strip() == r"\.":
                lendo_copia = False
                break
            if lendo_copia:
                registros.append(linha.strip().split('\t'))
    return registros


# --- Programa Principal ---
arquivo_sql = "ScriptShotcolordb.sql"

print("Carregando banco de dados da Coral... (Aguarde alguns segundos devido ao volume de dados)")

# Carrega as tabelas principais mapeadas
cores_padrao = carregar_tabela_sql(arquivo_sql, "corespadrao")
formulas_padrao = carregar_tabela_sql(arquivo_sql, "frmpadrao")
bases = carregar_tabela_sql(arquivo_sql, "bases")
linhas_produtos = carregar_tabela_sql(arquivo_sql, "linha")
embalagens = carregar_tabela_sql(arquivo_sql, "embalagens")

# Cria dicionários de apoio para busca rápida (ID -> Nome)
dict_bases = {b[0]: b[2] for b in bases if len(b) > 2}
dict_linhas = {l[0]: l[1] for l in linhas_produtos if len(l) > 1}
dict_embalagens = {e[0]: e[1] for e in embalagens if len(e) > 1}

print(f"Sucesso! {len(cores_padrao)} cores e {len(formulas_padrao)} fórmulas carregadas na memória.")

while True:
    termo_busca = input("\n🔎 Digite o nome da COR que deseja buscar (ou 'sair'): ").strip().upper()
    if termo_busca == 'SAIR' or not termo_busca:
        break

    # 1. Encontra a cor correspondente pelo nome na tabela 'corespadrao'
    # Estrutura comum: id_cor, codigo, nome/descricao, id_tabformulas...
    cores_encontradas = []
    for c in cores_padrao:
        if len(c) > 2 and (termo_busca in c[1].upper() or termo_busca in c[2].upper()):
            cores_encontradas.append(c)

    if not cores_encontradas:
        print("❌ Nenhuma cor encontrada com esse nome.")
        continue

    print(f"\nForam encontradas {len(cores_encontradas)} variações/leques para esta cor:")
    for idx, cor in enumerate(cores_encontradas[:10], 1):  # Mostra até as 10 primeiras correspondências
        id_cor = cor[0]
        cod_cor = cor[1]
        nome_cor = cor[2]
        print(f"  [{idx}] {nome_cor} (Código: {cod_cor})")

    # Pede para o usuário escolher qual variação da cor ele quer ver
    try:
        escolha = int(input("\nSelecione o número da cor para ver as fórmulas (ou 0 para cancelar): "))
        if escolha <= 0 or escolha > len(cores_encontradas):
            continue
        cor_selecionada = cores_encontradas[escolha - 1]
    except ValueError:
        print("Opção inválida.")
        continue

    id_cor_alvo = cor_selecionada[0]

    # 2. Busca todas as fórmulas associadas àquela cor na tabela 'frmpadrao'
    # Estrutura típica de frmpadrao: id_formula, id_cor, id_linha, id_base, id_emb, dosagem...
    formulas_da_cor = [f for f in formulas_padrao if len(f) > 4 and f[1] == id_cor_alvo]

    print(f"\n📋 Fórmulas encontradas para: {cor_selecionada[2]}")
    print("=" * 65)

    if not formulas_da_cor:
        print("  Nenhuma receita de dosagem vinculada diretamente a esta cor nesta tabela.")
    else:
        for f in formulas_da_cor:
            id_linha = f[2]
            id_base = f[3]
            id_emb = f[4]
            dosagem = f[5] if len(f) > 5 else "Não informada"

            nome_linha = dict_linhas.get(id_linha, f"Linha ID {id_linha}")
            nome_base = dict_bases.get(id_base, f"Base ID {id_base}")
            nome_emb = dict_embalagens.get(id_emb, f"Emb ID {id_emb}")

            print(f"📦 Produto/Linha: {nome_linha}")
            print(f"🧪 Base do Galão: {nome_base}")
            print(f"📏 Tamanho:       {nome_emb}")
            print(f"💧 Gotas/Gramas:  {dosagem}")
            print("-" * 65)
            