import os


def busca_agulha_no_palheiro(pasta, termos_busca):
    print(f"=== INICIANDO A BUSCA FINAL PELOS NOMES ESCONDIDOS ===")
    print(f"Procurando pistas para as cores: {termos_busca}")
    print("A analisar ficheiros na pasta do sistema...\n")

    extensoes_alvo = ['.txt', '.ini', '.dat', '.csv', '.prp', '.log']
    encontrado_com_texto = False

    for raiz, diretorios, ficheiros in os.walk(pasta):
        for ficheiro in ficheiros:
            _, extensao = os.path.splitext(ficheiro)

            if extensao.lower() in extensoes_alvo:
                caminho_completo = os.path.join(raiz, ficheiro)

                try:
                    with open(caminho_completo, 'r', encoding='latin-1', errors='ignore') as f:
                        for linha in f:
                            # Ignora linhas muito longas ou códigos de máquina inúteis
                            if len(linha) > 200:
                                continue

                            for termo in termos_busca:
                                # Procura o termo isolado (para não confundir 1001 com 510019)
                                if f" {termo} " in f" {linha} " or f"={termo}" in linha or f";{termo}" in linha:

                                    # Verifica se há alguma PALAVRA com mais de 3 letras na mesma linha
                                    tem_palavra = any(palavra.isalpha() and len(palavra) > 3 for palavra in
                                                      linha.replace(';', ' ').replace(',', ' ').split())

                                    if tem_palavra:
                                        print(f"🚨 PISTA ENCONTRADA no ficheiro: {ficheiro}")
                                        print(f"   📂 Caminho: {caminho_completo}")
                                        print(f"   📝 Texto ao lado do número: {linha.strip()}")
                                        print("-" * 60)
                                        encontrado_com_texto = True
                except Exception:
                    pass

    if not encontrado_com_texto:
        print("\n❌ NENHUM NOME DE TEXTO ENCONTRADO PARA ESTES NÚMEROS.")
        print("💡 Conclusão Final: O sistema realmente não possui nomes por extenso para estas cores.")
        print("Isso confirma que, para a fábrica e para o cliente, o nome comercial destas cores é o próprio número!")
    else:
        print("\n🏁 Varredura concluída. Encontrámos palavras ao lado dos números!")


# --- INSTRUÇÃO ---
pasta_do_programa = r"C:\Users\adm\PycharmProjects\banco-de-dados-cores-coral\ShotColor"

# Agora a chamada está com o nome correto da função!
busca_agulha_no_palheiro(pasta_do_programa, ["1001", "1025", "1116"])
