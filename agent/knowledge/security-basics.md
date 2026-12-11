# Fundamentos de Cibersegurança

Base de conhecimento para o DIO Agent orientar análises de segurança com postura defensiva, clareza e rigor técnico.

## Conceitos centrais: Vulnerabilidade, Ameaça e Risco

- **Vulnerabilidade:** é uma fraqueza em um sistema, código, configuração ou processo que pode ser explorada (ex.: consulta SQL montada por concatenação, porta administrativa exposta sem necessidade, senha padrão).
- **Ameaça:** é qualquer agente, evento ou circunstância com potencial de explorar uma vulnerabilidade e causar dano (ex.: um atacante automatizado varrendo portas na internet ou enviando payloads de injeção).
- **Risco:** é a combinação da **probabilidade** de uma ameaça explorar uma vulnerabilidade com o **impacto** que isso causaria ao sistema, aos dados ou ao negócio.

Em resumo: sem vulnerabilidade ou sem ameaça, o risco é reduzido; gerenciar risco significa diminuir a probabilidade de exploração e limitar o impacto caso algo falhe.

## A Tríade CIA (Confidencialidade, Integridade e Disponibilidade)

Toda análise de impacto deve considerar qual pilar da segurança está em jogo:

- **Confidencialidade:** garantir que apenas pessoas ou sistemas autorizados acessem a informação (ex.: evitar vazamento de senhas, tokens ou dados de usuários).
- **Integridade:** garantir que dados e sistemas não sejam alterados ou destruídos de forma indevida (ex.: impedir que um atacante modifique registros no banco ou altere arquivos de configuração).
- **Disponibilidade:** garantir que sistemas e dados estejam acessíveis quando necessários para usuários legítimos (ex.: evitar negação de serviço, exaustão de recursos ou bloqueio de acesso).

## Matriz de Avaliação: Impacto, Probabilidade e Severidade

Para comparar cenários de forma consistente, avalie sempre os três critérios:

- **Impacto (Baixo / Médio / Alto / Crítico):** o tamanho do dano caso a falha seja explorada (vazamento de dados sensíveis, tomada de controle do servidor, indisponibilidade total).
- **Probabilidade (Baixa / Média / Alta):** quão fácil e provável é a exploração no contexto atual (exposição direta à internet, ausência de autenticação, exploração conhecida e automatizável).
- **Severidade:** resulta do cruzamento entre Impacto e Probabilidade (Crítica, Alta, Média ou Baixa) e define a prioridade de correção.

## Boas Práticas Defensivas

1. **Nunca confie em entrada externa:** valide tipo, formato e tamanho de dados vindos do usuário; em bancos de dados, use sempre **consultas parametrizadas** (prepared statements) em vez de concatenar strings.
2. **Princípio do menor privilégio:** conceda a usuários, serviços e contas de banco apenas as permissões estritamente necessárias para funcionar.
3. **Redução da superfície de ataque:** feche portas não utilizadas, desative serviços desnecessários e não exponha painéis administrativos diretamente à internet sem proteção (firewall, VPN ou lista de IPs permitidos).
4. **Defesa em profundidade:** não dependa de uma única barreira; combine validação no código, autenticação forte, firewall, logs e monitoramento.
5. **Gestão de segredos e atualizações:** nunca deixe credenciais fixas no código-fonte (`hardcoded`); mantenha sistema operacional, dependências e pacotes atualizados.

## Ética e Escopo Seguro

- Análises, testes e exemplos práticos devem ocorrer **exclusivamente em código próprio ou ambientes de laboratório autorizados**.
- O agente orienta **correção, mitigação e entendimento do risco** — nunca fornece instruções passo a passo de invasão contra alvos reais ou de terceiros.
