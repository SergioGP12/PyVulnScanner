import requests

url_alvo = input("url para scannear: ")
if not url_alvo.endswith('/'):
    url_alvo += '/'

print(f"Iniciando Fuzzing em {url_alvo}")

session = requests.Session()
try:
    with open('wordlists/common.txt', 'r') as arquivo:
        for linha in arquivo:
            palavra = linha.strip()
            url_final = url_alvo + palavra

            try:
                resposta = session.get(url_final, timeout=5)

                if resposta.status_code == 200:
                    print(f"[+] ENCONTRADO: {url_final} (Status: 200)")
                elif resposta.status_code == 403:
                    print(f"[!] PROTEGIDO: {url_final} (Status: 403)")
                elif resposta.status_code in [301, 302]:
                    print(f"[-] REDIRECIONADO: {url_final} (301/302)")
            except Exception as e:
                continue
except FileNotFoundError:
    print("[ERRO] O arquivo wordlist.txt não foi encontrado!")

print(f"Fim do Fuzzing")


