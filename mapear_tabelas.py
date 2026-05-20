import os
import re


def mapear_todas_as_tabelas(arquivo_sql):
    if not os.path.exists(arquivo_sql):
        print(f"Arquivo {arquivo_sql} não encontrado.")
        return

    print(f"=== ANALISANDO ESTRUTURA DE: {arquivo_sql} ===")

    tabelas_encontradas = {}
    lendo_copia = False
    tabela_atual = ""
    linhas_contador = 0

    with open(arquivo_sql, 'r', encoding='utf-8', errors='ignore') as f:
        for linha in f:
            # Detecta o início de qualquer comando COPY (Inserção de dados)
            if linha.startswith("COPY "):
                match = re.match(r"COPY (\w+)", linha)
                if match:
                    tabela_atual = match.group(1)
                    lendo_copia = True
                    linhas_contador = 0
                continue

            # Detecta o fim do bloco de dados
            if lendo_copia and linha.strip() == r"\.":
                tabelas_encontradas[tabela_atual] = linhas_contador
                lendo_copia = False
                continue

            # Conta as linhas de dados dentro da tabela
            if lendo_copia:
                if linha.strip():  # ignora linhas totalmente vazias
                    linhas_contador += 1

    print("\n📊 TABELAS ENCONTRADAS NO SEU BANCO DE DADOS:")
    print("-" * 50)
    # Ordena as tabelas por quantidade de registros (as que têm mais dados aparecem primeiro)
    tabelas_ordenadas = sorted(tabelas_encontradas.items(), key=lambda x: x[1], reverse=True)

    for tabela, qtd in tabelas_ordenadas:
        print(f"🔹 Tabela: '{tabela}' -> Possui {qtd} registros.")

    print("-" * 50)
    print("\n💡 Dica: Procure na lista acima por nomes que tenham muitos registros.")


# Executa o mapeamento
mapear_todas_as_tabelas("ScriptShotcolordb.sql")
