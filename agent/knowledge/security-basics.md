# Fundamentos de Segurança

Vocabulário e boas práticas que o agente consulta ao analisar vulnerabilidades.

## Conceitos

| Termo | Definição | Exemplo |
|---|---|---|
| **Ativo** | Algo que tem valor e precisa ser protegido | Banco de clientes, servidor, código-fonte |
| **Vulnerabilidade** | Fraqueza que pode ser explorada | Consulta SQL montada por concatenação |
| **Ameaça** | Algo ou alguém que pode explorar uma vulnerabilidade | Atacante externo, funcionário malicioso, malware |
| **Exploit** | Técnica ou código que explora uma vulnerabilidade | Entrada que altera a lógica da consulta |
| **Superfície de ataque** | Conjunto de pontos por onde o sistema pode ser atacado | Portas abertas, endpoints, formulários |
| **Controle** | Medida que reduz risco | Firewall, autenticação multifator, validação |
| **Risco** | Chance de uma ameaça explorar uma vulnerabilidade, vezes o dano causado | Probabilidade × impacto |

Relação entre eles: uma **ameaça** explora uma **vulnerabilidade** de um **ativo**; o
**risco** mede o quanto isso importa; **controles** reduzem o risco.

**Severidade não é risco.** Severidade descreve o quão grave é a falha em si (por exemplo,
a nota CVSS de uma CVE). Risco depende do contexto: a mesma falha é arriscada num serviço
exposto na internet e pouco arriscada num sistema isolado sem dados sensíveis.

## Tríade CIA

| Propriedade | Garante | Falha típica | Controles comuns |
|---|---|---|---|
| **Confidencialidade** | Só quem deve acessa a informação | Vazamento de dados, credenciais expostas | Criptografia, controle de acesso, menor privilégio |
| **Integridade** | A informação não é alterada indevidamente | Adulteração de registros, injeção de comandos | Validação de entrada, assinaturas, hashes, logs de auditoria |
| **Disponibilidade** | O sistema funciona quando é preciso | Ataque de negação de serviço, falta de backup | Redundância, backups, limitação de taxa, monitoramento |

Toda análise deve dizer qual(is) propriedade(s) a falha afeta.

## Avaliação de risco

- **Impacto:** Baixo, Médio ou Alto, conforme o dano ao ativo e ao negócio.
- **Probabilidade:** Baixa, Média ou Alta, conforme exposição, facilidade de exploração e existência de exploração pública.
- **Severidade:** cruzamento dos dois (tabela na skill `vulnerability-analysis`).

## Referências de classificação

- **CWE:** catálogo de tipos de fraqueza (ex.: CWE-89, SQL Injection).
- **OWASP Top 10:** categorias mais comuns de risco em aplicações web (ex.: A03:2021 Injection).
- **MITRE ATT&CK:** técnicas usadas por atacantes (ex.: T1190, Exploit Public-Facing Application).
- **CVSS:** nota padronizada de severidade técnica de uma vulnerabilidade.

## Boas práticas

1. **Separar dado de comando.** Use consultas parametrizadas; nunca monte SQL, comandos de shell ou HTML concatenando entrada externa.
2. **Validar e tratar toda entrada externa** (tipo, tamanho, formato), tratando a validação como camada extra, não como substituta da separação acima.
3. **Menor privilégio.** Contas, processos e chaves com apenas o acesso necessário.
4. **Defesa em profundidade.** Várias camadas independentes; a falha de uma não derruba tudo.
5. **Guardar senhas apenas como hash** com algoritmo próprio para senhas (bcrypt, scrypt, Argon2), nunca em texto puro.
6. **Segredos fora do código** (variáveis de ambiente, cofre de segredos); nunca em repositório.
7. **Manter software atualizado** e acompanhar avisos de segurança das dependências.
8. **Reduzir a superfície de ataque:** desligar serviços e portas desnecessários, expor só o que precisa.
9. **Autenticação forte:** autenticação multifator onde possível, limite de tentativas de login.
10. **Registrar e monitorar:** logs de autenticação e de erros, sem gravar dados sensíveis neles.
11. **Backups testados** e plano de recuperação.
12. **Falhar de forma segura:** erros não devem revelar detalhes internos (stack traces, consultas SQL).
13. **Ambientes separados:** laboratório, homologação e produção com dados e credenciais distintos.
