---
description: "Ferramentas para análise dinâmica, fuzzing e exploração ética de aplicações web e APIs."
---

# 4. Segurança de Aplicações Web e APIs

Diferente das fases anteriores, voltadas à infraestrutura e rede, esta seção opera exclusivamente na Camada 7 do modelo OSI. O objetivo tático é a análise dinâmica (DAST) e a exploração lógica da aplicação para identificar vulnerabilidades inerentes ao código (como mapeadas pelo *OWASP Top 10*), incluindo injeções (SQLi, XSS), falhas de controle de acesso, SSRF e quebras de autenticação.

!!! warning "Proteja dados e ambientes produtivos"
    Testes ativos podem alterar dados, disparar transações e degradar aplicações. Prefira ambientes de homologação, use contas dedicadas e registre limites claros para ataques automatizados.

| Ferramenta | Abordagem | Melhor aplicação | Automação | No Kali |
| --- | --- | --- | --- | --- |
| Burp Suite | Proxy e testes manuais/assistidos | Validação lógica e manipulação fina de requisições | Parcial; recursos avançados dependem da edição | Já vem instalada |
| ZAP | Proxy e DAST aberto | Varredura automatizada em esteiras CI/CD | Alta, com CLI, API e Automation Framework | [Instalação avulsa](#42-zap-zed-attack-proxy) |
| SQLmap | Exploração especializada de SQLi | Confirmação e enumeração controlada de injeções SQL | Alta, orientada a parâmetros/requisições | Já vem instalada |
| ffuf | *Fuzzing* HTTP | Descoberta de conteúdo, parâmetros e *virtual hosts* | Alta, com filtros e saída estruturada | Já vem instalada |

## 4.1 Burp Suite — v2026.7 { #41-burp-suite }

<span class="tool-tag">web</span> <span class="tool-tag">vulnerabilidades</span> <span class="tool-tag">interface-gráfica</span>

**Para que serve:** Interceptar, inspecionar e modificar o tráfego de aplicações web durante testes.

| Ficha rápida | |
| --- | --- |
| Interface | Gráfica |
| Licença | Comercial (proprietária; edição Community gratuita) |
| Sistemas | Linux, Windows e macOS |
| No Kali | Já vem instalada (pacote `burpsuite`) |
| Site oficial | [portswigger.net/burp](https://portswigger.net/burp) |
| Documentação | [portswigger.net/burp/documentation](https://portswigger.net/burp/documentation) |

??? info "Como funciona"

    Desenvolvido pela PortSwigger em Java, o Burp Suite é uma plataforma integrada para testes de segurança em aplicações web, arquitetada em torno de um *proxy* de interceptação *man-in-the-middle* (MITM) que se posiciona entre o navegador do analista e o servidor alvo.

    Em baixo nível, ele termina a sessão TLS do cliente e estabelece uma nova conexão criptografada com o destino, utilizando um certificado raiz próprio (CA *self-signed*) instalado no navegador para descriptografar e permitir a manipulação em tempo real de requisições e respostas HTTP/HTTPS antes da retransmissão.

    Sobre essa camada de interceptação, a suíte agrega múltiplos módulos especializados (Repeater, Intruder, Scanner, Sequencer, Decoder), permitindo desde a manipulação manual granular de parâmetros até a automação de ataques de força bruta e a varredura ativa/passiva de vulnerabilidades lógicas.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| *Proxy* | Ver e editar requisições e respostas entre o navegador e a aplicação. |
| *Repeater* | Repetir uma requisição com pequenas mudanças e comparar as respostas. |
| *Intruder* | Testar muitos valores em pontos escolhidos de uma requisição. |
| *Scanner* | Procurar automaticamente falhas como SQLi e XSS (só na versão *Professional*). |
| Extensões | Acrescentar recursos pela *BApp Store* ou com extensões próprias. |

**Escolha quando:** quiser testar uma aplicação manualmente, com muitas extensões.

**Prefira outra quando:** quiser análise automática de código aberto: use o [ZAP](#42-zap-zed-attack-proxy).

**Sintaxe e Comandos Principais:** Sendo uma aplicação primariamente gráfica em Java, a interação via terminal no Kali Linux restringe-se à inicialização do processo e à configuração do ambiente:

```bash
# Inicialização padrão da interface gráfica (versão Community ou Professional)
burpsuite

# Inicialização em modo headless (sem GUI), útil para varreduras automatizadas via linha de comando na versão Professional
java -jar [caminho_burpsuite_pro.jar] --project-file=[projeto.burp] --config-file=[config.json] --unpause-spider-and-scanner
```

**Exemplo Prático de Aplicação:**

- **Cenário:** Durante uma auditoria de segurança em uma aplicação de *e-commerce*, o analista precisa validar se o fluxo de checkout é vulnerável a manipulação de preços (*price tampering*) ou a *Insecure Direct Object References* (IDOR), alterando o identificador de pedido de outro cliente para visualizar dados sensíveis não autorizados.
- **Execução Prática:** O analista configura o navegador para rotear o tráfego pelo *proxy* local (127.0.0.1:8080) do Burp Suite e realiza a navegação normal pela loja até a etapa de finalização de compra. A requisição de confirmação do pedido é capturada na aba *Proxy*, enviada ao *Repeater* (Ctrl+R), e o parâmetro order_id é manualmente alterado para o valor de um pedido pertencente a outro usuário.
- **Resultado Esperado:** Caso a aplicação não valide corretamente a propriedade do recurso (falha de *Broken Access Control*), o servidor retornará o código HTTP 200 juntamente com os dados completos do pedido de terceiros (endereço, itens e valores), confirmando a vulnerabilidade de IDOR para inclusão imediata no relatório de risco crítico.

## 4.2 ZAP (Zed Attack Proxy) — v2.17.0 { #42-zap-zed-attack-proxy }

<span class="tool-tag">web</span> <span class="tool-tag">vulnerabilidades</span> <span class="tool-tag">interface-gráfica</span> <span class="tool-tag">automação</span>

**Para que serve:** Testar aplicações web com *proxy* e *scanner* automático de código aberto.

| Ficha rápida | |
| --- | --- |
| Interface | Gráfica e terminal |
| Licença | Livre (Apache-2.0) |
| Sistemas | Linux, Windows e macOS |
| No Kali | Instalação avulsa (pacote `zaproxy`) |
| Site oficial | [zaproxy.org](https://www.zaproxy.org/) |
| Documentação | [zaproxy.org/docs](https://www.zaproxy.org/docs/) |

!!! info "Instalação avulsa: não vem por padrão no Kali"

    1. Atualize a lista de pacotes e instale:

        ```bash
        sudo apt update
        sudo apt install -y zaproxy
        ```

    2. Abra a interface gráfica:

        ```bash
        zaproxy
        ```

    3. No Kali, o `zap.sh` fica em `/usr/share/zaproxy/` e não entra no `PATH`. Nos comandos desta seção, use `zaproxy` no lugar de `zap.sh`.

    Fonte: [kali.org/tools/zaproxy](https://www.kali.org/tools/zaproxy/).

??? info "Como funciona"

    O ZAP (antigo OWASP ZAP) é um *proxy* de interceptação e *scanner* de vulnerabilidades de código aberto, desenvolvido em Java. Nasceu como projeto da OWASP, deixou a fundação em 2023 e, desde 2024, é mantido pela equipe do ZAP com patrocínio da Checkmarx. Foi arquitetado como alternativa livre e totalmente automatizável ao Burp Suite.

    Em baixo nível, sua operação central também se baseia em um *proxy* MITM com certificado raiz próprio, porém sua arquitetura é fundamentalmente orientada à automação: o ZAP expõe uma API REST completa e um motor de *scripting* (Zest, Python, JavaScript) que permite orquestrar rastreamentos (*spidering*), varreduras ativas e passivas inteiramente via linha de comando ou *pipelines* de CI/CD, sem dependência estrita da interface gráfica. O *Ajax Spider*, baseado no motor de navegação Selenium/HtmlUnit, complementa o rastreamento tradicional ao renderizar e interagir com aplicações que dependem intensamente de JavaScript (*Single Page Applications*).

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Rastreamento | Mapear páginas de aplicações tradicionais e de SPAs. |
| Varredura passiva e ativa | Encontrar falhas do *OWASP Top 10*, só observando ou também testando. |
| API REST | Controlar varreduras a partir de *pipelines*. |
| *Automation Framework* | Repetir a mesma análise com um plano em YAML. |
| Autenticação | Analisar áreas restritas com formulários, *scripts* ou *tokens*. |

**Escolha quando:** quiser análise automática de aplicações web com código aberto.

**Prefira outra quando:** quiser testes manuais com muitas extensões: use o [Burp Suite](#41-burp-suite).

**Sintaxe e Comandos Principais:**

```bash
# Inicialização da interface gráfica padrão
zaproxy

# Varredura rápida e automatizada via linha de comando (modo headless), com relatório em HTML
zap.sh -cmd -quickurl [https://alvo.com] -quickout [relatorio_zap.html]

# Execução de um plano declarativo via Automation Framework (YAML), integrável em esteiras CI/CD
zap.sh -cmd -autorun [plano_automacao.yaml]

# Inicialização em modo daemon expondo a API REST apenas localmente (evite 0.0.0.0, que expõe a API à rede)
zap.sh -daemon -host 127.0.0.1 -port 8090 -config api.key=[chave_api]
```

**Exemplo Prático de Aplicação:**

- **Cenário:** Uma equipe de DevSecOps precisa incorporar uma verificação de segurança dinâmica (DAST) automatizada ao *pipeline* de integração contínua, garantindo que nenhuma *build* seja promovida ao ambiente de produção caso vulnerabilidades de severidade alta sejam introduzidas na aplicação (https://staging.alvo.com), sem exigir intervenção manual de um analista.
- **Comando Executado:**

```bash
zap.sh -cmd -quickurl https://staging.alvo.com -quickprogress -quickout relatorio_zap_staging.xml
```

- **Resultado Esperado:** O ZAP executará em modo *headless* o rastreamento completo da aplicação seguido da varredura ativa padrão, exibindo o progresso percentual em tempo real no terminal (-quickprogress). Ao término, o relatório estruturado em XML será gerado, permitindo que um *script* subsequente na esteira de CI/CD analise a severidade dos achados e determine automaticamente a aprovação ou reprovação (*fail the build*) do *deploy*.

## 4.3 SQLmap — v1.10.6 { #43-sqlmap }

<span class="tool-tag">web</span> <span class="tool-tag">vulnerabilidades</span> <span class="tool-tag">terminal</span> <span class="tool-tag">automação</span>

**Para que serve:** Detectar e confirmar falhas de injeção SQL em aplicações web.

| Ficha rápida | |
| --- | --- |
| Interface | Terminal |
| Licença | Livre (GPL-2.0 ou posterior, com ressalvas do projeto) |
| Sistemas | Qualquer sistema com Python |
| No Kali | Já vem instalada (pacote `sqlmap`) |
| Site oficial | [sqlmap.org](https://sqlmap.org/) |
| Documentação | [Wiki do projeto](https://github.com/sqlmapproject/sqlmap/wiki) |

??? info "Como funciona"

    O SQLmap é uma ferramenta de exploração automatizada de injeção SQL (SQLi), desenvolvida em Python, projetada para detectar e explorar falhas de sanitização de entrada em camadas de persistência de dados. Em baixo nível, o motor opera através de um extenso conjunto de técnicas de inferência: *Boolean-based blind*, *Error-based*, *UNION query-based*, *Stacked queries* e *Time-based blind*, testando sistematicamente a resposta da aplicação a payloads booleanos e temporizados quando não há retorno direto de dados na tela.

    Uma vez confirmado o vetor de injeção, a ferramenta é capaz de impressão digital do SGBD (*fingerprinting* via banners e comportamento de funções nativas), enumeração de metadados (bancos, tabelas, colunas) através de consultas SQL cegas reconstruídas byte a byte, e, dependendo dos privilégios do usuário do banco, escalonamento para execução de comandos no sistema operacional subjacente via funcionalidades nativas do SGBD (ex: xp_cmdshell no MSSQL).

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Detecção de injeção | Descobrir se parâmetros, cabeçalhos ou *cookies* permitem injeção de SQL. |
| Vários bancos de dados | Avaliar aplicações com MySQL, PostgreSQL, MSSQL, Oracle, SQLite e outros. |
| Leitura de metadados e dados | Demonstrar quais informações ficariam expostas pela falha. |
| Variação de requisições | Avaliar se um WAF ou IPS reconhece variações do teste. |
| Acesso ao sistema | Demonstrar quando a falha alcança arquivos ou o sistema operacional do servidor. |

**Escolha quando:** o foco for confirmar injeção de SQL e medir seu impacto.

**Prefira outra quando:** quiser procurar outros tipos de falha na aplicação: use o [ZAP](#42-zap-zed-attack-proxy).

**Sintaxe e Comandos Principais:**

```bash
# Teste e identificação inicial de injeção em um parâmetro de URL específico
sqlmap -u [http://alvo.com/pagina.php?id=1]

# Varredura a partir de uma requisição HTTP bruta capturada (ex: exportada do Burp Suite), incluindo cookies de sessão
sqlmap -r [requisicao.txt] --batch

# Enumeração de bancos de dados e tabelas após confirmação da injeção
sqlmap -u [http://alvo.com/pagina.php?id=1] --dbs
sqlmap -u [http://alvo.com/pagina.php?id=1] -D [nome_do_banco] --tables

# Extração completa (dump) de uma tabela específica com aplicação de scripts de evasão de WAF
sqlmap -u [http://alvo.com/pagina.php?id=1] -D [banco] -T [tabela] --dump --tamper=space2comment
```

**Exemplo Prático de Aplicação:**

- **Cenário:** Durante a auditoria de uma aplicação de portal de notícias, o analista identifica que o parâmetro id na URL de exibição de artigos (http://alvo.com/noticia.php?id=15) retorna comportamentos distintos ao ser manipulado com aspas simples, sugerindo uma potencial injeção SQL cega (*blind*). O objetivo é confirmar a falha e extrair a tabela de credenciais administrativas sem interromper a disponibilidade do serviço.
- **Comandos Executados:**

```bash
sqlmap -u "http://alvo.com/noticia.php?id=15" --batch --dbs
sqlmap -u "http://alvo.com/noticia.php?id=15" -D portal_noticias -T usuarios_admin --dump
```

- **Resultado Esperado:** O SQLmap primeiramente confirmará o vetor de injeção (provavelmente do tipo *Time-based blind*), identificará o SGBD como MySQL e listará os bancos de dados disponíveis no servidor. Na segunda execução, a ferramenta reconstruirá byte a byte o conteúdo da tabela usuarios_admin, exibindo em formato tabular no terminal os hashes de senha e nomes de usuário administrativos, prontos para uma tentativa subsequente de quebra offline via [Hashcat](08-criptoanalise-senhas.md#81-hashcat) ou [John the Ripper](08-criptoanalise-senhas.md#82-john-the-ripper).

## 4.4 ffuf (Fuzz Faster U Fool) — v2.2.1 { #44-ffuf-fuzz-faster-u-fool }

<span class="tool-tag">web</span> <span class="tool-tag">terminal</span>

**Para que serve:** Descobrir diretórios, arquivos, parâmetros e *virtual hosts* em servidores web.

| Ficha rápida | |
| --- | --- |
| Interface | Terminal |
| Licença | Livre (MIT) |
| Sistemas | Linux, Windows e macOS |
| No Kali | Já vem instalada (pacote `ffuf`) |
| Site oficial | [github.com/ffuf/ffuf](https://github.com/ffuf/ffuf) |
| Documentação | [Wiki do projeto](https://github.com/ffuf/ffuf/wiki) |

??? info "Como funciona"

    O ffuf é uma ferramenta de *fuzzing* web de alto desempenho, escrita em linguagem Go, projetada para a descoberta de conteúdo e a manipulação sistemática de qualquer ponto de uma requisição HTTP através da substituição de uma palavra-chave (FUZZ) por entradas provenientes de uma *wordlist*.

    Em baixo nível, sua arquitetura aproveita a concorrência nativa do Go (*goroutines*) para disparar um volume massivo de requisições HTTP simultâneas, avaliando as respostas com base em filtros granulares de código de status, tamanho de resposta, contagem de palavras/linhas ou tempo de resposta, permitindo isolar resultados relevantes mesmo em aplicações que retornam página 200 genérica para recursos inexistentes (*soft 404s*). Sua flexibilidade de posicionamento do marcador FUZZ permite aplicá-lo não apenas a diretórios de URL, mas também a parâmetros, *headers*, valores de *cookies* e sub-domínios (*virtual host fuzzing*).

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Descoberta de conteúdo | Encontrar diretórios, arquivos e *endpoints* que não aparecem na navegação. |
| Subdomínios e parâmetros | Descobrir *virtual hosts* e entradas não documentadas. |
| Filtros de resposta | Separar resultados por código, tamanho, palavras, linhas ou tempo. |
| Várias listas | Combinar diferentes listas no mesmo teste. |
| Ritmo e recursão | Ajustar a carga sobre o servidor e aprofundar nos diretórios encontrados. |

**Escolha quando:** quiser descobrir conteúdo, parâmetros e *virtual hosts* com listas de nomes.

**Prefira outra quando:** quiser percorrer a aplicação e analisar falhas: use o [ZAP](#42-zap-zed-attack-proxy).

**Sintaxe e Comandos Principais:**

```bash
# Descoberta básica de diretórios e arquivos utilizando uma wordlist padrão
ffuf -w [wordlist.txt] -u [http://alvo.com/FUZZ]

# Fuzzing de subdomínios via manipulação do cabeçalho Host, filtrando por tamanho de resposta
ffuf -w [subdominios.txt] -u [https://alvo.com] -H "Host: FUZZ.alvo.com" -fs [tamanho_a_ignorar]

# Fuzzing de parâmetros em uma requisição POST, ocultando respostas com código 404
ffuf -w [parametros.txt] -u [http://alvo.com/login] -X POST -d "FUZZ=teste" -H "Content-Type: application/x-www-form-urlencoded" -fc 404

# Descoberta recursiva de diretórios com extensões específicas e múltiplas threads
ffuf -w [wordlist.txt] -u [http://alvo.com/FUZZ] -e .php,.bak,.zip -recursion -t 100
```

**Exemplo Prático de Aplicação:**

- **Cenário:** Após identificar que uma aplicação retorna sistematicamente o código HTTP 200 com um corpo de resposta idêntico (tamanho fixo de 3.245 bytes) para qualquer recurso inexistente (*soft 404*), o analista precisa localizar painéis administrativos e arquivos de backup ocultos em http://alvo.com sem que os falsos positivos poluam a saída.
- **Comando Executado:**

```bash
ffuf -w /usr/share/wordlists/dirb/common.txt -u http://alvo.com/FUZZ -e .php,.bak -fs 3245 -t 80 -o resultado_ffuf.json -of json
```

- **Resultado Esperado:** O ffuf disparará requisições concorrentes (80 *threads*) testando cada entrada da *wordlist* com e sem as extensões especificadas, filtrando ativamente qualquer resposta cujo tamanho seja exatamente 3.245 bytes (o padrão do *soft 404*). O terminal exibirá apenas as ocorrências anômalas e legítimas (ex: /admin.php retornando 200 com tamanho de resposta distinto, ou /backup.zip retornando 403), com os resultados estruturados persistidos no arquivo resultado_ffuf.json para posterior análise e inclusão no relatório técnico.
