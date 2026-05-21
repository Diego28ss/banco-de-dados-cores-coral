import os

try:
    import pyodbc
except ImportError:
    print("❌ Erro: A biblioteca 'pyodbc' não está instalada.")
    print("Execute 'pip install pyodbc' no terminal antes de rodar o código.")
    exit()


def investigar_arquivos_mdb(pasta):
    print(f"=== INVESTIGANDO FICHEIROS .MDB NA PASTA: {pasta} ===\n")

    arquivos_mdb = []
    for raiz, diretorios, ficheiros in os.walk(pasta):
        for ficheiro in ficheiros:
            if ficheiro.lower().endswith('.mdb'):
                arquivos_mdb.append(os.path.join(raiz, ficheiro))

    if not arquivos_mdb:
        print("Nenhum ficheiro .mdb encontrado.")
        return

    for arquivo in arquivos_mdb:
        nome_arquivo = os.path.basename(arquivo)
        print(f"\n📦 FICHEIRO ENCONTRADO: {nome_arquivo}")
        print(f"Caminho: {arquivo}")

        try:
            # String de conexão padrão do Windows para Access
            conn_str = rf"DRIVER={{Microsoft Access Driver (*.mdb, *.accdb)}};DBQ={arquivo};"
            conn = pyodbc.connect(conn_str)
            cursor = conn.cursor()

            # Lista as tabelas dentro do arquivo
            tabelas = [row.table_name for row in cursor.tables(tableType='TABLE')]
            print("Tabelas presentes neste banco de dados:")
            for tab in tabelas:
                print(f" - {tab}")

            conn.close()
        except Exception as e:
            print(f"⚠️ Não foi possível ler este ficheiro automaticamente.")
            print(f"Erro detalhado: {e}")
            print(
                "Nota: Isso geralmente acontece se o seu Python for 64-bits e o driver do Access for 32-bits (ou vice-versa).")
            print("-" * 80)


# Altere para o caminho real onde o sistema está instalado
pasta_do_programa = r"C:\Users\adm\PycharmProjects\banco-de-dados-cores-coral\ShotColor"
investigar_arquivos_mdb(pasta_do_programa)
