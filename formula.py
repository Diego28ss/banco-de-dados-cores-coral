import os


def analisar_catalogo_cores(arquivo_sql):
    if not os.path.exists(arquivo_sql):
        print(f"Arquivo {arquivo_sql} não encontrado.")
        return

    print(f"=== PROCURANDO CATÁLOGO DE CORES EM {arquivo_sql} ===")

    # Vamos procurar por tabelas que geralmente guardam as cores do sistema
    # Tabelas comuns no Shotcolor: 'cores', 'cores_personalizadas', 'formulas', 'itens_formula'
    tabelas_alvo = ["cores", "coresperson", "formulas", "produtos"]

    for tabela in tabelas_alvo:
        registros = []
        lendo_copia = False
        colunas = ""

        with open(arquivo_sql, 'r', encoding='utf-8', errors='ignore') as f:
            for linha in f:
                if linha.startswith(f"COPY {tabela} "):
                    colunas = linha.strip()
                    lendo_copia = True
                    continue
                if lendo_copia and linha.strip() == r"\.":
                    lendo_copia = False
                    break
                if lendo_copia:
                    registros.append(linha.strip().split('\t'))

        if registros:
            print(f"\n📊 Tabela encontrada: '{tabela}'")
            print(f"   Definição: {colunas}")
            print(f"   Quantidade total de registros: {len(registros)}")
            print(f"   Amostra das 5 primeiras cores/itens:")
            for reg in registros[:5]:
                # Exibe o ID e o Nome (geralmente as primeiras colunas)
                if len(reg) > 1:
                    print(f"    -> ID: {reg[0]} | Nome/Código: {reg[1]} | Detalhes: {reg[2:4]}")
        else:
            print(f"\n❌ Tabela '{tabela}' não continha dados ou não foi encontrada neste formato.")


# Executa a análise no banco principal
analisar_catalogo_cores("ScriptShotcolordb.sql")
