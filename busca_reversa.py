import os


def busca_reversa_sql(arquivo_sql, termo="ALGODAO EGIPCIO"):
    print(f"=== BUSCA REVERSA DO ELO PERDIDO: '{termo}' ===\n")

    if not os.path.exists(arquivo_sql):
        print(f"❌ Arquivo não encontrado: {arquivo_sql}")
        return

    linhas_encontradas = []

    with open(arquivo_sql, 'r', encoding='utf-8', errors='ignore') as f:
        linhas = f.readlines()

    for i, linha in enumerate(linhas):
        if termo in linha.upper():
            tabela_atual = "Desconhecida"
            # Volta para trás para achar de qual COPY essa linha faz parte
            for j in range(i, -1, -1):
                if linhas[j].startswith("COPY "):
                    tabela_atual = linhas[j].strip()
                    break

            print(f"🚨 ENCONTRADO NA TABELA: {tabela_atual}")
            print("Linha Exata no Banco:")
            print(f"👉 {linha.strip()}")
            print("-" * 60)


# --- INSTRUÇÃO ---
caminho_sql = r"C:\Users\adm\PycharmProjects\banco-de-dados-cores-coral\ShotColor\ScriptBanco\ScriptShotcolordb.sql"

busca_reversa_sql(caminho_sql)
