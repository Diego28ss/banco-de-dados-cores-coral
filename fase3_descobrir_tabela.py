import os


def descobrir_tabela_do_tradutor(arquivo_sql, termo="ALGODAO EGIPCIO"):
    print(f"=== PROCURANDO A TABELA DE '{termo}' ===")

    if not os.path.exists(arquivo_sql):
        print(f"❌ Ficheiro não encontrado: {arquivo_sql}")
        return

    ultima_tabela = "Desconhecida"

    with open(arquivo_sql, 'r', encoding='utf-8', errors='ignore') as f:
        for linha in f:
            # Memoriza qual foi a última tabela que começou a ser lida
            if linha.startswith("COPY "):
                ultima_tabela = linha.strip()

            # Se encontrar o nome da cor, avisa qual era a tabela
            if termo in linha.upper():
                print("🚨 ENCONTRÁMOS O TRADUTOR!")
                print(f"👉 Ele está guardado na: {ultima_tabela}")
                print(f"📝 Registo exato: {linha.strip()}")
                break  # Para a procura assim que encontrar


# --- INSTRUÇÃO ---
# Vamos apontar diretamente para o ficheiro que o scanner encontrou!
caminho_sql = r"C:\Users\adm\PycharmProjects\banco-de-dados-cores-coral\ShotColor\ScriptBanco\ScriptShotcolordb.sql"

descobrir_tabela_do_tradutor(caminho_sql)
