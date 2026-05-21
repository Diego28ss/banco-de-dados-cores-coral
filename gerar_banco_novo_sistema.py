import os
import csv


def extrair_dicionario_completo(arquivo_sql):
    print("=== EXTRAINDO O DICIONÁRIO COMPLETO PARA O NOVO SISTEMA ===")

    if not os.path.exists(arquivo_sql):
        print(f"❌ Arquivo não encontrado: {arquivo_sql}")
        return

    lista_cores = []
    lendo = False

    with open(arquivo_sql, 'r', encoding='utf-8', errors='ignore') as f:
        for linha in f:
            if linha.startswith("COPY corespadrao "):
                lendo = True
                continue
            if lendo and linha.strip() == r"\.":
                break
            if lendo:
                dados = linha.strip().split('\t')

                # Garante que a linha tem as colunas suficientes
                if len(dados) >= 6:
                    cor_id = dados[1].strip()  # O código que a máquina/fórmula usa
                    cor2_id = dados[2].strip() if len(dados) > 2 else ""  # Código auxiliar (ex: 82YY...)
                    nome_cor = dados[5].strip()  # O nome que aparece na tela do Shotcolor!
                    familia = dados[8].strip() if len(dados) > 8 else ""  # Ex: AMARELOS

                    # Limpa os nulos do PostgreSQL (\N)
                    if nome_cor == r"\N" or nome_cor == "":
                        # Se não tiver nome poético, o nome do sistema é o próprio código
                        nome_cor = cor2_id if cor2_id and cor2_id != r"\N" else cor_id

                    lista_cores.append({
                        'Nome para o Cliente Buscar': nome_cor,
                        'Código Técnico (Máquina)': cor_id,
                        'Família': familia if familia != r"\N" else "Sem Família"
                    })

    print(f"✅ Sucesso! Extraímos {len(lista_cores)} cores para o seu novo banco de dados.")

    # Exportando para CSV
    nome_planilha = "banco_novo_sistema_cores.csv"
    with open(nome_planilha, 'w', encoding='utf-8-sig', newline='') as f_csv:
        campos = ['Nome para o Cliente Buscar', 'Código Técnico (Máquina)', 'Família']
        writer = csv.DictWriter(f_csv, fieldnames=campos, delimiter=';')

        writer.writeheader()
        for cor in lista_cores:
            writer.writerow(cor)

    print(f"👉 Arquivo gerado: {os.path.abspath(nome_planilha)}")
    print("\nAmostra de como ficou o banco de dados do seu novo sistema:")
    print("-" * 75)
    for c in lista_cores[-15:]:  # Mostrando as últimas 15 da tabela
        print(f"Buscar por: {c['Nome para o Cliente Buscar']:<25} | Código Máquina: {c['Código Técnico (Máquina)']}")


# --- INSTRUÇÃO ---
caminho_sql = r"C:\Users\adm\PycharmProjects\banco-de-dados-cores-coral\ShotColor\ScriptBanco\ScriptShotcolordb.sql"
extrair_dicionario_completo(caminho_sql)
