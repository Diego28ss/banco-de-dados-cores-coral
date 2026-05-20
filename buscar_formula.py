import re
import os


def carregar_banco_formulas(arquivo_dat):
    formulas = []
    if not os.path.exists(arquivo_dat):
        return formulas

    with open(arquivo_dat, 'r', encoding='utf-8', errors='ignore') as f:
        conteudo = f.read()

    blocos = re.findall(r'@RUN(.*?)@END', conteudo, re.DOTALL)
    for bloco in blocos:
        prd = re.search(r'@PRD\s+"(.*?)制作"\s+"(.*?)"|@PRD\s+(.*?)\s+"(.*?)"', bloco)
        base = re.search(r'@BAS\s+"(.*?)"', bloco)
        clr = re.search(r'@CLR\s+"(.*?)"', bloco)
        frm = re.search(r'@FRM\s+"(.*?)"', bloco)
        can = re.search(r'@CAN\s+#\d+\s+"(.*?)"', bloco)

        produto_nome = prd.group(2) or prd.group(4) if prd else "Desconhecido"
        base_nome = base.group(1) if base else "Desconhecida"
        cor_nome = clr.group(1) if clr else "Desconhecida"
        componentes = frm.group(1) if frm else ""
        tamanho_lata = can.group(1) if can else "Não informado"

        formulas.append({
            'produto': produto_nome.strip(),
            'base': base_nome.strip(),
            'cor': cor_nome.strip(),
            'tamanho': tamanho_lata.strip(),
            'componentes': componentes.strip()
        })
    return formulas


def carregar_dados_sql(arquivo_sql, tabela_alvo):
    registros = []
    if not os.path.exists(arquivo_sql):
        return registros

    with open(arquivo_sql, 'r', encoding='utf-8', errors='ignore') as f:
        lendo_copia = False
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
arquivo_dat = "formula.dat"
arquivo_sql = "ScriptShotcolordb.sql"

print("Carregando bancos de dados na memória... Por favor, aguarde.")
lista_formulas = carregar_banco_formulas(arquivo_dat)
lista_bases = carregar_dados_sql(arquivo_sql, "bases")

print(f"Sucesso! {len(lista_formulas)} fórmulas e {len(lista_bases)} bases carregadas.")

# Sistema de busca em loop
while True:
    termo_busca = input("\nDigite o nome da COR ou PRODUTO que deseja buscar (ou 'sair'): ").strip().upper()
    if termo_busca == 'SAIR' or not termo_busca:
        break

    resultados = [f for f in lista_formulas if termo_busca in f['cor'].upper() or termo_busca in f['produto'].upper()]

    if not resultados:
        print("❌ Nenhuma fórmula encontrada para este termo.")
    else:
        print(f"\n🔎 Foram encontradas {len(resultados)} correspondência(s):")
        for idx, res in enumerate(resultados, 1):
            print(f"\n[{idx}] Opção Encontrada:")
            print(f"   🎨 Cor/Sistema: {res['cor']}")
            print(f"   📦 Produto:      {res['produto']}")
            print(f"   🧪 Base do Galão: {res['base']}")
            print(f"   📏 TAMANHO:      {res['tamanho']}")
            print(f"   💧 Dosagem dos Corantes: {res['componentes']}")

            # Tenta cruzar com a tabela de bases do SQL para trazer informações extras
            # Procura no SQL uma base que combine com a base da fórmula
            match_base = [b for b in lista_bases if
                          len(b) > 2 and res['base'].split()[-1] in b[1] or res['base'] in b[2].upper()]
            if match_base:
                print(f"   ℹ️  Info SQL da Base: Código '{match_base[0][1]}' - {match_base[0][2]}")