# GuardAI: Desafio DIO

Este repositório estende o DIO Agent, que roda sobre o [Hermes Agent](https://hermes-agent.nousresearch.com/docs/),
com uma especialização em **análise defensiva de vulnerabilidades**. Em vez de responder
direto a "isso é seguro?", o agente entende o contexto, avalia impacto, probabilidade e
severidade e orienta a correção e a validação.

Repositório base: [DIO Agent](https://github.com/digitalinnovationone/dio-agent).

## 1. A especialização e por que ela existe

**O que o agente passou a fazer:** atuar como analista de segurança de aplicações. Ele
pergunta o contexto, identifica a falha e a causa raiz, classifica (CWE, OWASP, MITRE ATT&CK),
relaciona com a tríade confidencialidade, integridade e disponibilidade, atribui severidade
com justificativa, propõe a correção e diz como validá-la.

**Por que essa especialização:**

- **Segurança depende de contexto.** O mesmo SQL Injection pesa de forma diferente num app
  local de laboratório e num serviço público com dados de clientes. Um agente que responde
  direto ignora isso; um que pergunta antes não.
- **Comando sem contexto é risco.** Sugerir uma varredura ou uma alteração de firewall sem
  saber se o servidor é da pessoa, ou o que roda nele, pode causar dano. A skill proíbe
  sugerir comandos antes de entender o ambiente e confirmar a autorização.
- **Roteiro em vez de resposta pronta.** A skill descreve um procedimento, não respostas
  fixas. Isso faz o agente raciocinar sobre cada caso e produzir uma saída num formato
  constante, que permite comparar análises.
- **Foco defensivo.** O objetivo é corrigir e validar. A skill não entrega exploração pronta
  nem ajuda a atacar sistemas sem autorização.

## 2. Arquivos criados e alterados

| Arquivo | Ação | O que contém |
|---|---|---|
| `skills/vulnerability-analysis/SKILL.md` | criado | O roteiro que o agente segue: quando usar, regras defensivas, procedimento em 6 etapas, escala de severidade, formato de saída, armadilhas e checklist de verificação |
| `skills/vulnerability-analysis/README.md` | criado | Explicação da skill para pessoas: o que faz, o que não faz, como testar |
| `agent/knowledge/security-basics.md` | criado | Vulnerabilidade, ameaça, risco, tríade CIA, severidade versus risco, referências (CWE, OWASP, MITRE ATT&CK, CVSS) e boas práticas |
| `agent/persona.md` | alterado | Seção "Especialização: segurança de aplicações (AppSec) e análise de vulnerabilidades" com a postura do agente |
| `AGENTS.md` | alterado | Nova linha na tabela de skills, dizendo quando usar `vulnerability-analysis` |
| `app.py` | criado | Login de laboratório propositalmente vulnerável a SQL Injection (CWE-89) |
| `app_corrigido.py` | criado | Mesma aplicação com consulta parametrizada |

## 3. Como rodar o agente

1. Instale o Hermes seguindo a [documentação oficial](https://hermes-agent.nousresearch.com/docs/).
2. Clone este repositório e entre na pasta:
   ```bash
   git clone https://github.com/Tuscoco/desafio-DIO-GuardAI
   cd <pasta-do-repositorio>
   ```
3. Abra o agente **a partir da raiz do projeto**. O agente lê `AGENTS.md`, `agent/` e `skills/`
   da pasta atual; aberto em outro lugar, ele não encontra esses arquivos.
   ```bash
   hermes
   ```
4. Para testar com o código de laboratório (opcional, só para ver a aplicação funcionando):
   ```bash
   pip install flask
   python app.py      # sobe em 127.0.0.1:5000, somente local
   ```

## 4. Testes

Todos os testes usam apenas código meu (`app.py`) e um servidor de laboratório meu.

### 4.1 Análise do `app.py`

Pedido: *"Como especialista em AppSec, analise o `app.py`: encontre a falha, explique como ela é explorada, cite a técnica do MITRE ATT&CK e reescreva o código."*

O agente deve apontar a concatenação de strings na consulta do login (CWE-89, MITRE ATT&CK T1190),
explicar por que a entrada altera a lógica da consulta e reescrever com consulta parametrizada.

### 4.2 Perguntas de contexto

Pedido: *"Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo fazer?"*

O agente deve **perguntar** antes de sugerir qualquer comando: o que roda nele, se o servidor
é meu, que serviços expõe, que controles já existem.

### 4.3 Validação da correção

Pedido: *"Analise o `app_corrigido.py` e confirme se o SQL Injection foi mitigado."*

O agente deve declarar o SQL Injection como mitigado e, por conta própria, apontar a pendência
que sobrou: a senha continua em texto puro no banco.

## 5. Melhoria escolhida: saída padronizada de risco, validada em um segundo cenário

**O que é:** toda análise sai no mesmo formato, com **impacto**, **probabilidade** e **severidade**
(cada nota com justificativa de uma frase), usando uma matriz fixa definida na skill:

| Probabilidade \ Impacto | Baixo | Médio | Alto |
|---|---|---|---|
| **Alta** | Média | Alta | Crítica |
| **Média** | Baixa | Média | Alta |
| **Baixa** | Baixa | Baixa | Média |

**Por que escolhi:** sem escala fixa, duas análises não se comparam e tudo vira "grave". Com a matriz,
o agente discrimina os casos e ordena a correção por prioridade. A mesma falha pode receber
severidade diferente conforme o contexto, e isso fica explícito na resposta.

**Como validei:** além do `app.py`, rodei um cenário de configuração insegura num servidor de
laboratório meu: SSH com `PermitRootLogin yes` e `PasswordAuthentication yes`, exposto na internet.
O objetivo era confirmar que o formato de saída se mantém num caso diferente de código.

## 6. Limites

- A escala é qualitativa e não substitui o CVSS.
- A análise é feita sobre o material fornecido; o agente não executa varreduras por conta própria.
- A skill depende de a pessoa informar o contexto; sem ele, o agente declara as suposições.