---
description: "Ferramentas para analisar a segurança de sites, aplicações web e APIs: para que servem e quando usar cada uma."
revisado: 2026-12-22
---

# 4. Segurança de Aplicações Web e APIs

Reúne ferramentas que analisam sites, aplicações web e APIs. Desenvolvedores e auditores as usam para encontrar falhas como as do *OWASP Top 10*. Burp Suite favorece testes manuais, ZAP automatiza a análise com código aberto, SQLmap trata de injeção de SQL, ffuf descobre conteúdo e parâmetros, WPScan se dedica ao WordPress e mitmproxy é um *proxy* programável.

!!! warning "Proteja dados e ambientes produtivos"
    Testes ativos podem alterar dados, disparar transações e degradar aplicações. Prefira ambientes de homologação, use contas dedicadas e registre limites claros para ataques automatizados.

<!-- gerado: tabela -->

| Ferramenta | Para que serve | Destaca-se em | Interface | Licença | No Kali |
| --- | --- | --- | --- | --- | --- |
| [Burp Suite](#41-burp-suite) | Interceptar, inspecionar e modificar o tráfego de aplicações web durante testes. | Testes manuais detalhados, com muitas extensões; parte dos recursos é paga | Gráfica | Comercial (proprietária; edição Community gratuita) | Já vem instalada |
| [ZAP](#42-zap-zed-attack-proxy) | Testar aplicações web com *proxy* e *scanner* automático de código aberto. | Análise automática e gratuita, fácil de incluir na integração contínua | Gráfica e terminal | Livre (Apache-2.0) | [Instalação avulsa](#42-zap-zed-attack-proxy) |
| [SQLmap](#43-sqlmap) | Detectar e confirmar falhas de injeção SQL em aplicações web. | Foco em injeção de SQL: confirma a falha e mede o impacto | Terminal | Livre (GPL-2.0 ou posterior, com ressalvas do projeto) | Já vem instalada |
| [ffuf](#44-ffuf-fuzz-faster-u-fool) | Descobrir diretórios, arquivos, parâmetros e *virtual hosts* em servidores web. | Busca rápida de conteúdo sem link no site, a partir de listas de nomes | Terminal | Livre (MIT) | Já vem instalada |
| [WPScan](#45-wpscan) | Verificar a segurança de sites WordPress, com seus temas e extensões. | Foco em WordPress: versão, temas e extensões com falhas conhecidas | Terminal | Própria (WPScan Public Source License): gratuita, exceto para uso comercial | Já vem instalada |
| [mitmproxy](#46-mitmproxy) | Interceptar, inspecionar e modificar o tráfego HTTP com um *proxy* programável em Python. | Tráfego HTTP automatizado com *scripts* em Python, em código aberto | Terminal e web | Livre (MIT) | Já vem instalada |

<!-- /gerado -->

## 4.1 Burp Suite <span class="tool-version">v2026.12.4</span> { #41-burp-suite data-toc-label="4.1 Burp Suite" }

<span class="tool-tag">web</span> <span class="tool-tag">vulnerabilidades</span> <span class="tool-tag">interface-gráfica</span>

**Para que serve:** Interceptar, inspecionar e modificar o tráfego de aplicações web durante testes.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Testes manuais detalhados, com muitas extensões; parte dos recursos é paga |
| Interface | Gráfica |
| Licença | Comercial (proprietária; edição Community gratuita) |
| Sistemas | Linux, Windows e macOS |
| No Kali | Já vem instalada (pacote `burpsuite`) |
| Site oficial | [portswigger.net/burp](https://portswigger.net/burp) |
| Documentação | [portswigger.net/burp/documentation](https://portswigger.net/burp/documentation) |

??? info "Como funciona"

    O Burp Suite, da PortSwigger, é escrito em Java e fica entre o navegador e o servidor. Para mostrar o conteúdo de conexões HTTPS, ele usa um certificado próprio, que o navegador de testes precisa aceitar.

    Cada módulo cuida de uma tarefa sobre o tráfego capturado: o Repeater reenvia requisições alteradas, o Intruder automatiza variações e o Scanner, só na versão paga, procura falhas.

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

# Abertura de um projeto existente em modo headless (sem GUI), sem pausar o Spider e o Scanner (versão Professional)
java -Djava.awt.headless=true -jar <burpsuite_pro.jar> --project-file=<projeto.burp> --config-file=<config.json> --unpause-spider-and-scanner
```

**Exemplo de uso:**

**Situação:** Observar as requisições de uma aplicação de testes sua.

```bash
burpsuite
```

**O que observar:** Com o navegador usando o *proxy* `127.0.0.1:8080`, cada requisição aparece na aba *Proxy* e pode ser repetida e alterada no *Repeater*.

**Veja também:** [mitmproxy](#46-mitmproxy) (alternativa: *proxy* programável em Python) · [ffuf](#44-ffuf-fuzz-faster-u-fool) (complemento: descobre conteúdo com listas de nomes) · [SQLmap](#43-sqlmap) (complemento: avalia injeção de SQL)

## 4.2 ZAP (Zed Attack Proxy) <span class="tool-version">v2.17.1</span> { #42-zap-zed-attack-proxy data-toc-label="4.2 ZAP" }

<span class="tool-tag">web</span> <span class="tool-tag">vulnerabilidades</span> <span class="tool-tag">interface-gráfica</span> <span class="tool-tag">automação</span>

**Para que serve:** Testar aplicações web com *proxy* e *scanner* automático de código aberto.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Análise automática e gratuita, fácil de incluir na integração contínua |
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

    3. No Kali, o comando é `zaproxy`. Em outros sistemas, use o `zap.sh` da pasta de instalação, com as mesmas opções.

    Fonte: [kali.org/tools/zaproxy](https://www.kali.org/tools/zaproxy/).

??? info "Como funciona"

    O ZAP, escrito em Java, também fica entre o navegador e o servidor, com certificado próprio. Ele percorre a aplicação sozinho e procura falhas. Em páginas que dependem de JavaScript, o *Ajax Spider* controla um navegador, por padrão o Firefox.

    Tudo pode ser comandado por API, *scripts* ou linha de comando, sem abrir a interface gráfica, o que facilita o uso em CI/CD.

    Nasceu na OWASP, deixou a fundação em 2023 e, desde 2024, é mantido por sua equipe com patrocínio da Checkmarx.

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
zaproxy -cmd -quickurl https://site.example -quickout <relatorio.html>

# Execução de um plano declarativo via Automation Framework (YAML), integrável em esteiras CI/CD
zaproxy -cmd -autorun <plano.yaml>

# Inicialização em modo daemon expondo a API REST apenas localmente (evite 0.0.0.0, que expõe a API à rede)
zaproxy -daemon -host 127.0.0.1 -port 8090 -config api.key=<chave_de_api>
```

**Exemplo de uso:**

**Situação:** Fazer uma análise rápida de um ambiente de testes seu pelo terminal.

```bash
zaproxy -cmd -quickurl https://staging.site.example -quickprogress -quickout relatorio_zap.html
```

**O que observar:** O progresso no terminal e, ao final, um relatório com os alertas por nível de risco.

**Veja também:** [Nikto](03-analise-vulnerabilidades.md#34-nikto) (alternativa: verifica só a configuração do servidor) · [ffuf](#44-ffuf-fuzz-faster-u-fool) (complemento: descobre conteúdo com listas de nomes) · [SQLmap](#43-sqlmap) (complemento: aprofunda a avaliação de injeção de SQL)

## 4.3 SQLmap <span class="tool-version">v1.10.12</span> { #43-sqlmap data-toc-label="4.3 SQLmap" }

<span class="tool-tag">web</span> <span class="tool-tag">vulnerabilidades</span> <span class="tool-tag">terminal</span> <span class="tool-tag">automação</span>

**Para que serve:** Detectar e confirmar falhas de injeção SQL em aplicações web.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Foco em injeção de SQL: confirma a falha e mede o impacto |
| Interface | Terminal |
| Licença | Livre (GPL-2.0 ou posterior, com ressalvas do projeto) |
| Sistemas | Qualquer sistema com Python |
| No Kali | Já vem instalada (pacote `sqlmap`) |
| Site oficial | [sqlmap.org](https://sqlmap.org/) |
| Documentação | [Wiki do projeto](https://github.com/sqlmapproject/sqlmap/wiki) |

??? info "Como funciona"

    O SQLmap, escrito em Python, altera os parâmetros de uma requisição e compara as respostas. Quando a página não mostra erro nem dados, ele usa diferenças de conteúdo ou de tempo de resposta para saber se a falha existe.

    Confirmada a falha, ele identifica o banco de dados e lista o que ficaria exposto, como tabelas e colunas. O impacto depende das permissões do usuário que a aplicação usa no banco.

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
sqlmap -u http://site.example/pagina.php?id=1

# Varredura a partir de uma requisição HTTP bruta capturada (ex: exportada do Burp Suite), incluindo cookies de sessão
sqlmap -r <requisicao> --batch

# Enumeração de bancos de dados e tabelas após confirmação da injeção
sqlmap -u http://site.example/pagina.php?id=1 --dbs
sqlmap -u http://site.example/pagina.php?id=1 -D <banco> --tables

# Extração completa (dump) de uma tabela específica com aplicação de scripts de evasão de WAF
sqlmap -u http://site.example/pagina.php?id=1 -D <banco> -T <tabela> --dump --tamper=space2comment
```

**Exemplo de uso:**

**Situação:** Conferir se um parâmetro de uma aplicação vulnerável do seu laboratório permite injeção de SQL.

```bash
sqlmap -u "http://192.168.56.40/noticia.php?id=15" --batch --dbs
```

**O que observar:** A indicação de que o parâmetro é vulnerável ou não, o tipo de injeção, o banco de dados identificado e os nomes dos bancos.

**Veja também:** [Burp Suite](#41-burp-suite) (alternativa: testes manuais em cada requisição) · [ffuf](#44-ffuf-fuzz-faster-u-fool) (complemento: descobre parâmetros da aplicação)

## 4.4 ffuf (Fuzz Faster U Fool) <span class="tool-version">v2.3.0</span> { #44-ffuf-fuzz-faster-u-fool data-toc-label="4.4 ffuf" }

<span class="tool-tag">web</span> <span class="tool-tag">terminal</span>

**Para que serve:** Descobrir diretórios, arquivos, parâmetros e *virtual hosts* em servidores web.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Busca rápida de conteúdo sem link no site, a partir de listas de nomes |
| Interface | Terminal |
| Licença | Livre (MIT) |
| Sistemas | Linux, Windows e macOS |
| No Kali | Já vem instalada (pacote `ffuf`) |
| Site oficial | [github.com/ffuf/ffuf](https://github.com/ffuf/ffuf) |
| Documentação | [Wiki do projeto](https://github.com/ffuf/ffuf/wiki) |

??? info "Como funciona"

    O ffuf, escrito em Go, troca a palavra `FUZZ` por cada item de uma lista e envia muitas requisições ao mesmo tempo. A palavra pode ficar no endereço, em um parâmetro, em um cabeçalho ou em um *cookie*.

    Filtros por código, tamanho, quantidade de palavras ou tempo de resposta separam o que interessa, mesmo em sites que respondem 200 para páginas que não existem.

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
ffuf -w <wordlist> -u http://site.example/FUZZ

# Fuzzing de subdomínios via manipulação do cabeçalho Host, filtrando por tamanho de resposta
ffuf -w <wordlist> -u https://site.example -H "Host: FUZZ.site.example" -fs <tamanho>

# Fuzzing de parâmetros em uma requisição POST, ocultando respostas com código 404
ffuf -w <wordlist> -u http://site.example/login -X POST -d "FUZZ=teste" -H "Content-Type: application/x-www-form-urlencoded" -fc 404

# Descoberta recursiva de diretórios com extensões específicas e múltiplas threads
ffuf -w <wordlist> -u http://site.example/FUZZ -e .php,.bak,.zip -recursion -t 100
```

**Exemplo de uso:**

**Situação:** Descobrir arquivos e diretórios de um servidor web do seu laboratório.

```bash
ffuf -w /usr/share/wordlists/dirb/common.txt -u http://192.168.56.40/FUZZ -e .php,.bak -o resultado_ffuf.json -of json
```

**O que observar:** Código, tamanho e número de palavras de cada resposta; diferenças de tamanho ajudam a separar o que existe do que não existe.

**Veja também:** [Burp Suite](#41-burp-suite) (alternativa: testa muitos valores em uma requisição) · [CeWL](08-criptoanalise-senhas.md#84-cewl) (complemento: cria listas com palavras do site) · [Crunch](08-criptoanalise-senhas.md#83-crunch) (complemento: gera listas por tamanho e padrão)

## 4.5 WPScan <span class="tool-version">v4.2.1</span> { #45-wpscan data-toc-label="4.5 WPScan" }

<span class="tool-tag">web</span> <span class="tool-tag">vulnerabilidades</span> <span class="tool-tag">terminal</span>

**Para que serve:** Verificar a segurança de sites WordPress, com seus temas e extensões.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Foco em WordPress: versão, temas e extensões com falhas conhecidas |
| Interface | Terminal |
| Licença | Própria (WPScan Public Source License): gratuita, exceto para uso comercial |
| Sistemas | Linux e macOS (Windows: não confirmado) |
| No Kali | Já vem instalada (pacote `wpscan`) |
| Site oficial | [wpscan.com](https://wpscan.com/) |
| Documentação | [Wiki do projeto](https://github.com/wpscanteam/wpscan/wiki/WPScan-User-Documentation) |

??? info "Como funciona"

    O WPScan é um *scanner* em Ruby dedicado ao WordPress. Ele identifica a versão do sistema, o tema e as extensões a partir do que o site expõe publicamente, com detecção passiva, ativa ou mista.

    Para relacionar o que encontrou a vulnerabilidades conhecidas, consulta a base da WPScan por meio de um *token* de API, com cota gratuita diária. Sem o *token*, a identificação continua funcionando, mas os dados de vulnerabilidade não aparecem.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Detecção de versão | Saber se o WordPress está atualizado. |
| Extensões e temas | Identificar componentes instalados e os que têm falhas conhecidas. |
| Consulta à base de vulnerabilidades | Ver quais falhas afetam as versões encontradas, com *token* de API. |
| Arquivos expostos | Encontrar cópias de configuração e exportações de banco acessíveis. |
| Listagem de usuários | Conferir se o site revela nomes de usuário. |
| Formatos de saída | Guardar o resultado em texto ou JSON. |

**Escolha quando:** o site usar WordPress.

**Prefira outra quando:** o site não usar WordPress ou quiser analisar a aplicação inteira: use o [ZAP](#42-zap-zed-attack-proxy).

**Sintaxe e Comandos Principais:**

```bash
# Atualização da base local
wpscan --update

# Verificação padrão de um site
wpscan --url https://site.example

# Extensões e temas vulneráveis, com token de API
wpscan --url https://site.example --enumerate vp,vt --api-token <token>

# Resultado salvo em JSON
wpscan --url https://site.example --format json --output <resultado.json>
```

**Exemplo de uso:**

**Situação:** Verificar um site WordPress do seu laboratório.

```bash
wpscan --url http://192.168.56.45 --enumerate vp,vt --format cli
```

**O que observar:** A versão do WordPress, o tema e as extensões encontradas; sem *token* de API, a saída avisa que os dados de vulnerabilidade não foram consultados.

**Veja também:** [Nuclei](03-analise-vulnerabilidades.md#31-nuclei) (alternativa: verificações com modelos prontos) · [Nikto](03-analise-vulnerabilidades.md#34-nikto) (complemento: confere a configuração do servidor web)

## 4.6 mitmproxy <span class="tool-version">v12.3.2</span> { #46-mitmproxy data-toc-label="4.6 mitmproxy" }

<span class="tool-tag">web</span> <span class="tool-tag">tráfego</span> <span class="tool-tag">terminal</span> <span class="tool-tag">interface-gráfica</span>

**Para que serve:** Interceptar, inspecionar e modificar o tráfego HTTP com um *proxy* programável em Python.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Tráfego HTTP automatizado com *scripts* em Python, em código aberto |
| Interface | Terminal e web |
| Licença | Livre (MIT) |
| Sistemas | Linux, Windows e macOS |
| No Kali | Já vem instalada (pacote `mitmproxy`) |
| Site oficial | [mitmproxy.org](https://mitmproxy.org/) |
| Documentação | [docs.mitmproxy.org](https://docs.mitmproxy.org/stable/) |

??? info "Como funciona"

    O mitmproxy é um *proxy* interativo de código aberto, escrito em Python, para HTTP/1, HTTP/2 e WebSockets, com suporte a TLS. O projeto reúne três programas: `mitmproxy`, com interface no terminal; `mitmweb`, com interface no navegador; e `mitmdump`, para uso sem interação.

    Para mostrar o conteúdo de conexões TLS, ele usa uma autoridade certificadora própria, que precisa ser instalada no dispositivo de testes; a página `mitm.it`, aberta por meio do *proxy*, oferece o certificado. *Scripts* em Python podem ler e alterar cada requisição e resposta.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Interceptação | Ver, pausar e editar requisições e respostas. |
| Três interfaces | Trabalhar no terminal, no navegador ou sem interação. |
| Gravação e repetição | Guardar conversas completas e repeti-las depois. |
| *Scripts* em Python | Automatizar análises e mudanças no tráfego. |
| Modos de *proxy* | Usar como *proxy* comum, reverso ou transparente, conforme o ambiente. |

**Escolha quando:** quiser inspecionar ou automatizar tráfego HTTP com código aberto.

**Prefira outra quando:** quiser um conjunto completo de testes em interface gráfica: use o [Burp Suite](#41-burp-suite).

**Atenção:** O tráfego interceptado pode conter senhas e outros dados sensíveis.

**Sintaxe e Comandos Principais:**

```bash
# Interface no terminal (proxy na porta 8080)
mitmproxy

# Interface no navegador
mitmweb

# Gravação do tráfego em arquivo, sem interface
mitmdump -w <arquivo>

# Leitura de um arquivo gravado
mitmproxy -r <arquivo>

# Execução com um script em Python
mitmdump -s <script.py>
```

**Exemplo de uso:**

**Situação:** Observar no navegador o tráfego de uma aplicação de testes sua.

```bash
mitmweb --listen-port 8080
```

**O que observar:** Com a aplicação usando o *proxy* `127.0.0.1:8080`, cada requisição aparece na página aberta pelo mitmweb, com cabeçalhos, conteúdo e tempo de resposta.

**Veja também:** [ZAP](#42-zap-zed-attack-proxy) (alternativa: análise automática com código aberto) · [Wireshark](10-engenharia-reversa-malware.md#103-wireshark) (complemento: mostra também outros protocolos de rede)
