import os


def escanear_banco_por_nomes(arquivo_sql):
    if not os.path.exists(arquivo_sql):
        print(f"Arquivo {arquivo_sql} não encontrado.")
        return

    print("=== ESCANEANDO TABELA CORESPADRAO EM BUSCA DE NOMES TEXTUAIS ===")

    linhas_com_nomes_reais = []
    total_linhas_lidas = 0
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
                total_linhas_lidas += 1
                dados = linha.strip().split('\t')

                # Procura em qualquer uma das colunas por textos longos que não sejam apenas números ou códigos de leque com pontos
                for coluna in dados[1:]:
                    texto = coluna.strip()
                    # Se a coluna tiver mais de 4 letras, não for puramente número e não contiver pontos comuns de códigos (ex: G8.03.79)
                    if len(texto) > 4 and not texto.isdigit() and "." not in texto and "/" not in texto:
                        linhas_com_nomes_reais.append((total_linhas_lidas, dados))
                        break  # Já achou algo nesta linha, passa para a próxima

    print(f"\nVarredura concluída. Total de linhas analisadas: {total_linhas_lidas}")
    print(f"Linhas suspeitas de conter nomes em português: {len(linhas_com_nomes_reais)}")

    if linhas_com_nomes_reais:
        print("\nAmostra de linhas encontradas com nomes/textos reais:")
        print("-" * 80)
        for idx, dados_linha in linhas_com_nomes_reais[:20]:  # Mostra as primeiras 20 que encontrar
            print(f"Linha original #{idx} -> Dados: {dados_linha}")
    else:
        print("\nℹ️ Nenhuma palavra ou nome por extenso foi encontrado na tabela 'corespadrao'.")
        print("Isso confirma que este banco armazena as cores estritamente por CÓDIGOS TÉCNICOS (Ex: G8.03.79).")


escanear_banco_por_nomes("ScriptShotcolordb.sql")
