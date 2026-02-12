import requests

print("Digite a URL com o marcador FUZZ (ex: http://site.com/api?id=FUZZ)")
url_alvo = input("url para scannear: ")

print(f"Iniciando Fuzzing em {url_alvo}")

session = requests.Session()
try:
    with open('wordlists/payload.txt', 'r') as arquivo:
        for linha in arquivo:
            palavra = linha.strip()
            url_final = url_alvo.replace("FUZZ", palavra)

            try:
                resposta = session.get(url_final, timeout=5)

                tamanho = len(resposta.text)

                print(f"[+] Testando {palavra} | Status: {resposta.status_code} | Tamanho: {tamanho}")
            except requests.exceptions.RequestException:
                print(f"[!] Erro ao conectar com o payload: {palavra}")
except FileNotFoundError:
    print("[ERRO] O arquivo payload.txt não foi encontrado!")

print(f"Fim do Fuzzing")


