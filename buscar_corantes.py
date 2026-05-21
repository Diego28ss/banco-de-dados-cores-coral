import os


def procurar_tabela_corantes(arquivo_sql):
    print("=== À PROCURA DA TABELA DE CORANTES/PIGMENTOS ===\n")

    if not os.path.exists(arquivo_sql):
        print(f"❌ Ficheiro não encontrado: {arquivo_sql}")
        return

    # Palavras-chave que os programadores costumam usar para esta tabela
    palavras_suspeitas = ['corante', 'colorant', 'pigment', 'componente', 'ingrediente']
    encontrou_algo = False

    with open(arquivo_sql, 'r', encoding='utf-8', errors='ignore') as f:
        linhas = f.readlines()

    for i, linha in enumerate(linhas):
        if linha.startswith("COPY "):
            nome_tabela = linha.split(' ')[1].lower()

            # Se o nome da tabela contiver alguma das palavras suspeitas
            if any(palavra in nome_tabela for palavra in palavras_suspeitas):
                encontrou_algo = True
                print(f"🚨 POSSÍVEL TABELA ENCONTRADA!")
                print(f"Estrutura: {linha.strip()}")
                print("Amostra dos primeiros corantes cadastrados:")

                # Imprime as próximas 10 linhas (que são os dados dos corantes)
                for j in range(1, 15):
                    if i + j < len(linhas) and not linhas[i + j].startswith(r"\."):
                        print(f"  👉 {linhas[i + j].strip()}")
                print("-" * 70)

    if not encontrou_algo:
        print("❌ Nenhuma tabela óbvia de corantes foi encontrada pelas palavras-chave.")
        print("Vamos ter que listar todas as tabelas do banco para procurar manualmente.")


# --- INSTRUÇÃO ---
caminho_sql = r"C:\Users\adm\PycharmProjects\banco-de-dados-cores-coral\ShotColor\ScriptBanco\ScriptShotcolordb.sql"
procurar_tabela_corantes(caminho_sql)
