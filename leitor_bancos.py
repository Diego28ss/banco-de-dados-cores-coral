import re
import os


def ler_formula_dat(caminho_arquivo):
    print(f"\n=== LENDO ARQUIVO: {os.path.basename(caminho_arquivo)} ===")
    if not os.path.exists(caminho_arquivo):
        print("Arquivo não encontrado.")
        return

    with open(caminho_arquivo, 'r', encoding='utf-8', errors='ignore') as f:
        conteudo = f.read()

    # Encontra os blocos entre @RUN e @END
    blocos = re.findall(r'@RUN(.*?)@END', conteudo, re.DOTALL)

    for i, bloco in enumerate(blocos, start=1):
        print(f"\nFórmula #{i}:")
        # Extrai metadados comuns do formato .dat
        prd = re.search(r'@PRD\s+"(.*?)制作"\s+"(.*?)"|@PRD\s+(.*?)\s+"(.*?)"', bloco)
        base = re.search(r'@BAS\s+"(.*?)"', bloco)
        clr = re.search(r'@CLR\s+"(.*?)"', bloco)
        frm = re.search(r'@FRM\s+"(.*?)"', bloco)

        if prd:
            print(f"  Produto: {prd.group(2) or prd.group(4)}")
        if base:
            print(f"  Base: {base.group(1)}")
        if clr:
            print(f"  Cor/Sistema: {clr.group(1)}")
        if frm:
            print(f"  Componentes da Fórmula: {frm.group(1)}")


def extrair_dados_sql(caminho_arquivo):
    print(f"\n=== EXTRAINDO DADOS DO SQL: {os.path.basename(caminho_arquivo)} ===")
    if not os.path.exists(caminho_arquivo):
        print("Arquivo não encontrado.")
        return

    with open(caminho_arquivo, 'r', encoding='utf-8', errors='ignore') as f:
        linhas = f.readlines()

    lendo_copia = False
    nome_tabela = ""
    colunas = ""
    dados_tabela = []
    contagem_tabelas = 0

    for linha in linhas:
        # Detecta o início de um bloco de dados COPY
        if linha.startswith("COPY "):
            match = re.match(r"COPY (\w+) \((.*?)\)", linha)
            if match:
                nome_tabela = match.group(1)
                colunas = match.group(2)
                lendo_copia = True
                dados_tabela = []
                # Limita a leitura para não inundar o terminal (mostra as primeiras 5 tabelas)
                contagem_tabelas += 1
                if contagem_tabelas > 5:
                    lendo_copia = False
            continue

        # Detecta o fim do bloco de dados COPY
        if lendo_copia and linha.strip() == r"\.":
            lendo_copia = False
            print(f"\nTabela encontrada: '{nome_tabela}'")
            print(f"  Campos: {colunas}")
            print(f"  Registros extraídos (amostra de até 3):")
            for registro in dados_tabela[:3]:
                print(f"    {registro}")
            if len(dados_tabela) > 3:
                print(f"    ... e mais {len(dados_tabela) - 3} registros.")
            continue

        # Se estiver dentro do bloco, armazena as linhas de dados (separadas por tabulação)
        if lendo_copia:
            dados_tabela.append(linha.strip().split('\t'))


# --- Execução do Script ---
# Altere os nomes das variáveis abaixo se os seus arquivos estiverem em pastas específicas
arquivo_dat = "formula.dat"
arquivo_sql1 = "criabancoshotcolor.sql"
arquivo_sql2 = "ScriptShotcolordb.sql"

# Executa as leituras
ler_formula_dat(arquivo_dat)
extrair_dados_sql(arquivo_sql1)
extrair_dados_sql(arquivo_sql2)
