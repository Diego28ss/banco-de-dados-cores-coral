import os
import csv


def extrair_dicionario_corantes(arquivo_sql):
    print("=== EXTRAINDO A TABELA DE CORANTES ===")

    if not os.path.exists(arquivo_sql):
        print(f"❌ Arquivo não encontrado: {arquivo_sql}")
        return

    lista_corantes = []
    lendo = False

    with open(arquivo_sql, 'r', encoding='utf-8', errors='ignore') as f:
        for linha in f:
            if linha.startswith("COPY corantes "):
                lendo = True
                continue
            if lendo and linha.strip() == r"\.":
                break
            if lendo:
                dados = linha.strip().split('\t')

                if len(dados) >= 4:
                    id_corante = dados[0].strip()
                    letra_codigo = dados[1].strip()
                    canister = dados[2].strip()
                    nome_corante = dados[3].strip()

                    lista_corantes.append({
                        'ID na Fórmula': id_corante,
                        'Letra (Código)': letra_codigo,
                        'Nome do Pigmento': nome_corante,
                        'Posição na Máquina (Canister)': canister
                    })

    # Exportando para CSV
    nome_planilha = "banco_novo_sistema_corantes.csv"
    with open(nome_planilha, 'w', encoding='utf-8-sig', newline='') as f_csv:
        campos = ['ID na Fórmula', 'Letra (Código)', 'Nome do Pigmento', 'Posição na Máquina (Canister)']
        writer = csv.DictWriter(f_csv, fieldnames=campos, delimiter=';')

        writer.writeheader()
        for corante in lista_corantes:
            writer.writerow(corante)

    print(f"✅ Sucesso! Extraímos {len(lista_corantes)} corantes para o seu novo banco de dados.")
    print(f"👉 Arquivo gerado: {os.path.abspath(nome_planilha)}")


# --- INSTRUÇÃO ---
caminho_sql = r"C:\Users\adm\PycharmProjects\banco-de-dados-cores-coral\ShotColor\ScriptBanco\ScriptShotcolordb.sql"
extrair_dicionario_corantes(caminho_sql)
