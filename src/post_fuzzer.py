import requests

url_alvo = input("url para scannear: ")

print(f"Iniciando Fuzzing em {url_alvo}")

session = requests.Session()

with open('relatorio_vulns.txt', 'a') as relatorio:
    try:
        with open('wordlists/payload.txt', 'r') as arquivo:
            for linha in arquivo:
                palavra = linha.strip()

                #Testar campo username
                dados_post = {
                    "username": palavra,
                    "password": "123"
                }

                try:
                    resposta = session.post(url_alvo, data=dados_post, timeout=5)
                    tamanho = len(resposta.text)

                    if resposta.status_code == 500:
                        msg = f"[!] VULNERAVEL? Payload: {palavra:<15} | Status: 500 | Tamanho: {tamanho}"
                        print(msg)
                        relatorio.write(msg + "\n")
                    elif resposta.status_code == 200:
                        print(f"[+] NORMAL: {palavra:<15} | Status: 200 | Tamanho: {tamanho}")
                    else:
                        print(f"[-] Outro: {palavra:<15} | Status:200 | Tamanho: {tamanho}")

                except Exception as e:
                    print(f"[!] Erro na conexao: {e}")
    except FileNotFoundError:
        print("[ERRO] O arquivo payload.txt não foi encontrado!")

print(f"Fim do Fuzzing. Resultados guardados em 'relatorio_vulns.txt'.")


