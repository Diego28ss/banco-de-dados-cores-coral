import os

try:
    from dbfread import DBF
except ImportError:
    print("❌ Erro: A biblioteca 'dbfread' não está instalada.")
    print("Execute 'pip install dbfread' no terminal antes de rodar o código.")
    exit()


def investigar_arquivos_dbf(pasta):
    print(f"=== INVESTIGANDO FICHEIROS .DBF NA PASTA: {pasta} ===\n")

    arquivos_dbf = []
    for raiz, diretorios, ficheiros in os.walk(pasta):
        for ficheiro in ficheiros:
            if ficheiro.lower().endswith('.dbf'):
                arquivos_dbf.append(os.path.join(raiz, ficheiro))

    if not arquivos_dbf:
        print("Nenhum ficheiro .dbf encontrado.")
        return

    for arquivo in arquivos_dbf:
        nome_arquivo = os.path.basename(arquivo)
        print(f"📦 FICHEIRO ENCONTRADO: {nome_arquivo}")
        print(f"Caminho: {arquivo}")

        try:
            # Abre a tabela DBF
            tabela = DBF(arquivo, encoding='latin-1')  # latin-1 é o padrão para sistemas antigos em português

            # Mostra as colunas (os nomes dos campos)
            print("Colunas presentes:")
            print(tabela.field_names)

            print("\nAmostra dos 5 primeiros registos:")
            for i, registro in enumerate(tabela):
                if i >= 5:  # Mostra apenas os primeiros 5
                    break
                print(f"  {registro}")

            print("-" * 80)

        except Exception as e:
            print(f"⚠️ Não foi possível ler este ficheiro. Erro: {e}")
            print("-" * 80)


# Altere para o caminho real onde o sistema está instalado
pasta_do_programa = r"C:\Users\adm\PycharmProjects\banco-de-dados-cores-coral\ShotColor"
investigar_arquivos_dbf(pasta_do_programa)
