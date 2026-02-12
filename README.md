# PyVuln Scanner

Um conjunto de ferramentas de **Web Fuzzing** e descobertas de vulnerabilidades desenvolvido em Python.
Este projeto foi criado no âmbito dos meus estudos de Ciência de Computadores para compreender a interação entre clientes HTTP e servidores Web, bem como a deteção de anomalias em APIs.

## Funcionalidades

O projeto divide-se em três módulos principais:

1.  **Discovery Fuzzer (`dir_fuzzer.py`):**
    * Realiza ataques de dicionário para descobrir diretórios e ficheiros ocultos.
    * Filtra respostas baseadas em Status Codes (200, 403).

2.  **Parameter Fuzzer (`param_fuzzer.py`):**
    * Testa parâmetros GET na URL.
    * Deteta anomalias baseadas na variação do tamanho da resposta (Content-Length).

3.  **POST Form Fuzzer (`post_fuzzer.py`):**
    * Automatiza testes em formulários de Login/Registo.
    * Identifica potenciais vulnerabilidades (como SQL Injection) analisando erros de servidor (Status 500).
    * Gera relatórios automáticos em 'relatorio_vulns.txt'.

## Instalação e Uso

### Pré-requisitos
* Python 3.x
* Git

### Instalação

```bash
# Clone o repositório
git clone https://github.com/SergioGP12/PyVulnScanner.git

# Entre na pasta
cd PyVulnScanner

# Crie um ambiente virtual
python3 -m venv venv
source venv/bin/activate    # Linux/Mac
# venv/Scripts/activate     # Windows

# Instale as dependências
pip install -r requirements.txt
```

## Como Testar (Laboratório Local)

Este projeto inclui um servidor vulnerável (`tests/vulnerable_app.py`) para que possa testar as ferramentas em segurança.

1.  **Abra um terminal e inicie o alvo:**
    ```bash
    python3 tests/vulnerable_app.py
    ```
    *O servidor ficará a rodar em `http://127.0.0.1:5000` (Não feche este terminal!)*

2.  **Abra um segundo terminal e execute os ataques:**

    * **Para descobrir pastas escondidas:**
        ```bash
        python3 src/dir_fuzzer.py
        ```
    * **Para testar falhas de XSS (Reflected):**
        ```bash
        python3 src/param_fuzzer.py
        ```
    * **Para testar falhas de Login (SQL Injection):**
        ```bash
        python3 src/post_fuzzer.py
        ```

## Disclaimer

Esta ferramenta foi desenvolvida estritamente para fins educacionais e académicos. O autor não se responsabiliza pelo uso indevido desta ferramenta em alvos para os quais o utilizador não tenha autorização explícita.