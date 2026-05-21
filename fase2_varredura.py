import os


def varredura_de_texto(pasta, termo="ALGODAO"):
    print(f"=== INICIANDO VARREDURA PELO TERMO '{termo}' ===")
    print(f"Pasta alvo: {pasta}")
    print("Por favor, aguarde... Lendo o conteúdo dos ficheiros...\n")

    # Extensões que vamos tentar ler (ignoramos imagens e executáveis para ser mais rápido)
    extensoes_alvo = ['.txt', '.ini', '.dat', '.dbf', '.sql', '.prp', '.dci', '.db', '']

    arquivos_encontrados = []

    for raiz, diretorios, ficheiros in os.walk(pasta):
        for ficheiro in ficheiros:
            _, extensao = os.path.splitext(ficheiro)

            if extensao.lower() in extensoes_alvo:
                caminho_completo = os.path.join(raiz, ficheiro)

                try:
                    # Abre em modo binário e ignora erros de caracteres para conseguir ler até ficheiros .dbf ou .dat
                    with open(caminho_completo, 'r', encoding='latin-1', errors='ignore') as f:
                        for num_linha, linha in enumerate(f, 1):
                            if termo.upper() in linha.upper():
                                print(f"🚨 BINGO! Termo encontrado no ficheiro: {ficheiro}")
                                print(f"   📂 Caminho: {caminho_completo}")
                                # Mostra um pedacinho do texto onde achou (limitado a 150 caracteres para não poluir)
                                print(f"   📝 Trecho: {linha.strip()[:150]}")
                                print("-" * 60)
                                arquivos_encontrados.append(caminho_completo)
                                break  # Achou neste ficheiro, pula para o próximo ficheiro
                except Exception as e:
                    # Se o ficheiro estiver bloqueado pelo Windows, apenas ignora
                    pass

    if not arquivos_encontrados:
        print(f"❌ O termo '{termo}' não foi encontrado em texto legível.")
        print("Isso significa que o dicionário está encriptado ou dentro dos ficheiros .mdb (Access).")
    else:
        print(f"\n🏁 Varredura concluída! Termo encontrado em {len(arquivos_encontrados)} ficheiro(s).")


# --- INSTRUÇÃO ---
pasta_do_programa = r"C:\Users\adm\PycharmProjects\banco-de-dados-cores-coral\ShotColor"

varredura_de_texto(pasta_do_programa, "ALGODAO EGIPCIO")
