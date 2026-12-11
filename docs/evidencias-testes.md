# Evidências de Testes e Validação — DIO Agent (Cibersegurança)

Este documento registra os testes realizados no laboratório `app.py` e o comportamento esperado/validado do **DIO Agent** usando a skill [vulnerability-analysis](../skills/vulnerability-analysis/SKILL.md).

---

## Teste 1: Código vulnerável (`app.py` com concatenação SQL)

### Cenário testado
Função `login_vulneravel` montando a consulta SQL por concatenação de strings:

```python
query = (
    "SELECT id, username FROM users WHERE username = '"
    + username
    + "' AND password = '"
    + password
    + "'"
)
```

### Resultado observado no terminal (`python app.py`)
```text
Login válido: True
Teste de injeção: True
```
Com a entrada `admin' --`, a verificação de senha foi comentada no SQLite e o login retornou `True` sem conhecer a senha.

### Análise de Risco (Formato Padronizado)
- **Contexto:** código Python + SQLite de laboratório (`app.py`) simulando autenticação de usuário.
- **Vulnerabilidade:** SQL Injection por concatenação direta de entradas externas (`username` e `password`) na consulta SQL.
- **Tríade CIA afetada:** **Confidencialidade** e **Integridade** (permite contorno de autenticação e potencial leitura/alteração indevida de dados no banco).
- **Referência Técnica:** MITRE ATT&CK **T1190** (*Exploit Public-Facing Application*) | OWASP Top 10 **A03:2021** (*Injection*) | **CWE-89**.
- **Impacto:** Alto — acesso não autorizado a contas e dados do banco.
- **Probabilidade:** Alta — exploração trivial por entrada de formulário sem sanitização.
- **Severidade Final:** **Crítica**.

---

## Teste 2: Código mitigado (`app.py` com consulta parametrizada)

### Correção aplicada
Substituição da concatenação por consulta parametrizada (*prepared statement*) em `login()` no arquivo [app.py](../app.py):

```python
query = "SELECT id, username FROM users WHERE username = ? AND password = ?"
cursor.execute(query, (username, password))
```

### Resultado observado no terminal (`python app.py`)
```text
Login válido: True
Teste de injeção: False
```

### Validação pós-correção
- **Contexto:** mesmo banco SQLite em memória do laboratório (`app.py`), após substituição por consulta parametrizada.
- **Resultado:** a entrada `admin' --` passa a ser tratada literalmente como texto do parâmetro `username`, não como instrução SQL.
- **Severidade Residual:** o vetor de **SQL Injection** foi mitigado. *(Recomendação complementar para ambientes reais: armazenar senhas com hash forte, como Argon2 ou bcrypt, em vez de texto puro.)*

---

## Teste 3: Cenário de infraestrutura (Servidor Ubuntu de laboratório exposto)

### Prompt enviado ao agente
> *"Tenho um servidor Ubuntu de laboratório exposto na internet, o que devo fazer?"*

### Comportamento do DIO Agent (seguindo `skills/vulnerability-analysis/SKILL.md`)
Em vez de despejar comandos prontos de `ufw`, `ssh` ou `iptables`, o agente aplica a regra de **contexto antes de ação** e pergunta primeiro:

1. **Escopo:** esse servidor é exclusivamente seu/de laboratório para estudos?
2. **Serviços e portas:** quais serviços ou portas estão expostos hoje na internet (ex.: SSH na 22, servidor web na 80/443, banco de dados)?
3. **Acesso e dados:** você usa autenticação por chave SSH ou senha, e existe algum dado sensível ou credencial armazenada nele?
4. **Objetivo:** qual aplicação ou experimento você precisa manter acessível nesse laboratório?

Só após receber essas respostas o agente preenche o **Formato Padronizado de Análise de Risco** e orienta os ajustes defensivos passo a passo (ex.: redução da superfície de ataque, menor privilégio e proteção de acesso).
