---
description: "Técnicas e ferramentas de reconhecimento passivo e OSINT para mapear superfícies de ataque sem interação direta com o alvo."
---

# 1. Reconhecimento Passivo e OSINT

Como fase inicial do ciclo de vida de um engajamento de segurança ofensiva, esta etapa concentra-se na coleta de informações em fontes abertas (*Open Source Intelligence* — OSINT) e na correlação de inteligência de ameaças, sem interação direta com a infraestrutura do alvo (técnicas que geram consultas ativas, como a força bruta de DNS, são indicadas nos respectivos exemplos). O objetivo é mapear a superfície de ataque externa — domínios, subdomínios, endereços de e-mail, credenciais expostas e relações organizacionais — minimizando a probabilidade de detecção e maximizando o volume de contexto disponível antes das fases subsequentes, que exigem varreduras e interação ativa contra o ambiente avaliado.

| Ferramenta | Camada/escopo principal | Melhor aplicação | Principal cuidado | No Kali |
| --- | --- | --- | --- | --- |
| theHarvester | Camada 7, fontes públicas e APIs | Coleta inicial de e-mails, subdomínios e IPs de um domínio | Várias fontes exigem chaves de API; os resultados precisam de validação | Já vem instalada |
| Recon-ng | *Framework* modular com banco SQLite | Centralizar e correlacionar descobertas por *workspace* | Alguns módulos geram consultas ativas, como a força bruta de DNS | Já vem instalada |
| Amass | Superfície externa: DNS, ASN e *CT logs* | Inventário profundo de subdomínios e ativos | O modo ativo interage com a infraestrutura do alvo; exige escopo autorizado | Já vem instalada |
| Maltego | Análise de vínculos em grafo | Correlacionar entidades e visualizar relações | *Transforms* podem rodar em servidores de terceiros, que recebem as consultas | [Instalação avulsa](#14-maltego) |
| SpiderFoot | Automação OSINT orientada a eventos | Varreduras recursivas e monitoramento contínuo | Execuções amplas geram grande volume de dados para triagem | Já vem instalada |

## 1.1 TheHarvester — v4.11.1 { #11-theharvester }

<span class="tool-tag">osint</span> <span class="tool-tag">terminal</span>

**Para que serve:** Coletar e-mails, subdomínios e endereços IP de um domínio em fontes públicas.

| Ficha rápida | |
| --- | --- |
| Interface | Terminal |
| Licença | Livre (GPL-2.0) |
| Sistemas | Linux (outros: não confirmado) |
| No Kali | Já vem instalada (pacote `theharvester`) |
| Site oficial | [github.com/laramies/theHarvester](https://github.com/laramies/theHarvester) |
| Documentação | [Wiki do projeto](https://github.com/laramies/theHarvester/wiki) |

??? info "Como funciona"

    O theHarvester é um *script* desenvolvido em Python projetado para a automação da coleta de dados de inteligência em fontes abertas. Operando em nível de aplicação (Camada 7 do modelo OSI), ele realiza requisições iterativas a motores de busca públicos, servidores de chaves PGP e APIs de terceiros (como Shodan, Hunter.io, e DNSdumpster) para compilar metadados associados a um domínio alvo.

    A arquitetura da ferramenta minimiza o tráfego de rede direto contra a infraestrutura do alvo, caracterizando-se primariamente como uma técnica de reconhecimento passivo, mitigando a probabilidade de detecção por sistemas de prevenção de intrusão (IPS).

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Coleta de subdomínios e endereços | Conhecer subdomínios, IPs e URLs ligados a um domínio, a partir de fontes públicas. |
| Coleta de e-mails | Saber quais e-mails corporativos estão expostos na web. |
| Integração com APIs | Ampliar os resultados com serviços de inteligência de ameaças. |
| Relatórios estruturados | Levar os resultados para outras ferramentas em XML ou JSON. |

**Escolha quando:** quiser uma coleta inicial e rápida sobre um domínio.

**Prefira outra quando:** precisar de um inventário mais profundo de subdomínios: use o [Amass](#13-owasp-amass).

**Sintaxe e Comandos Principais:**

```bash
# Sintaxe básica para pesquisa passiva
theHarvester -d [dominio.com] -b [fonte_ou_all] -l [limite_de_resultados]

# Sintaxe para execução abrangente com exportação de dados
theHarvester -d [dominio.com] -b all -l 500 -f [nome_do_arquivo_de_saida]
```

**Exemplo Prático de Aplicação:**

- **Cenário:** Em um engajamento de *Penetration Testing* modalidade *Black Box* contra a organização "alvo.com", o analista necessita mapear a superfície de ataque externa e identificar um padrão de nomenclatura de e-mails corporativos (ex: *nome.sobrenome@alvo.com*). O objetivo é alimentar uma futura campanha de *password spraying* ou engenharia social, sem disparar alertas nos *firewalls* da organização.
- **Comando Executado:**

```bash
theHarvester -d alvo.com -b all -l 500 -f recon_alvo_inicial
```

- **Resultado Esperado:** O comando consultará todas as fontes públicas disponíveis (all), limitando a busca a 500 resultados por fonte de pesquisa, e salvará a saída estruturada nos formatos XML e JSON no arquivo recon_alvo_inicial, contendo os e-mails e subdomínios vinculados a "alvo.com".

## 1.2 Recon-ng — v5.1.2 { #12-recon-ng }

<span class="tool-tag">osint</span> <span class="tool-tag">terminal</span> <span class="tool-tag">automação</span>

**Para que serve:** Reunir e organizar pesquisas em fontes abertas, com módulos e banco de dados próprio.

| Ficha rápida | |
| --- | --- |
| Interface | Terminal |
| Licença | Livre (GPL-3.0) |
| Sistemas | Linux (outros: não confirmado) |
| No Kali | Já vem instalada (pacote `recon-ng`) |
| Site oficial | [github.com/lanmaster53/recon-ng](https://github.com/lanmaster53/recon-ng) |
| Documentação | [Wiki do projeto](https://github.com/lanmaster53/recon-ng/wiki) |

!!! warning "Projeto sem atualizações recentes"
    O código do Recon-ng não muda desde novembro de 2024 (verificado em novembro de 2026). A ferramenta continua no conjunto padrão do Kali, mas módulos que dependem de APIs externas podem falhar. Alternativas em desenvolvimento ativo: [BBOT](https://github.com/blacklanternsecurity/bbot) e, para subdomínios, [Subfinder](https://github.com/projectdiscovery/subfinder).

??? info "Como funciona"

    O recon-ng é um framework de reconhecimento web completo, desenvolvido em Python, que adota uma arquitetura modular análoga ao Metasploit. Diferente de scripts isolados, ele utiliza uma base de dados SQLite estruturada para armazenar hosts, contatos, localizações e vulnerabilidades, permitindo a correlação de dados entre diferentes módulos.

    O sistema opera através de uma interface de linha de comando (CLI) que gerencia workspaces, garantindo a segregação de dados entre diferentes projetos de auditoria. Sua extensibilidade via APIs de terceiros permite a automação de consultas complexas e o processamento de grandes volumes de dados de inteligência sem interação direta com o alvo.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Módulos por tipo | Escolher só o necessário entre módulos de descoberta, exploração, importação, pesquisa e relatório. |
| Inventário em banco de dados | Guardar e consultar em tabelas o que foi encontrado. |
| *Marketplace* de módulos | Instalar e atualizar módulos conforme a necessidade. |
| Normalização de dados | Comparar, no mesmo formato, informações de várias fontes. |

**Escolha quando:** quiser organizar pesquisas em um ambiente modular com banco próprio.

**Prefira outra quando:** preferir varreduras automáticas com interface web: use o [SpiderFoot](#15-spiderfoot).

**Sintaxe e Comandos Principais:**

```bash
# Inicialização do framework
recon-ng

# Gerenciamento de espaços de trabalho (workspaces)
workspaces create [nome_do_projeto]
workspaces list

# Instalação e carregamento de módulos via Marketplace
marketplace install [modulo]
modules load [modulo]

# Configuração de chaves de API (ex: Shodan, Virustotal)
keys add [nome_da_api] [valor_da_chave]

# Execução de fluxo de trabalho (exemplo: busca de hosts)
info              # Exibe opções do módulo carregado
options set SOURCE [alvo.com]
run
```

**Exemplo Prático de Aplicação:**

- **Cenário:** Durante a fase de reconhecimento de uma infraestrutura baseada em nuvem, é necessário identificar todos os subdomínios de uma organização e verificar se algum está associado a serviços de armazenamento expostos. O analista utiliza o recon-ng para centralizar as descobertas em um único banco de dados, facilitando a exportação posterior para ferramentas de análise de vulnerabilidades.
- **Comandos Executados:**

```bash
recon-ng
workspaces create auditoria_nuvem
marketplace install recon/domains-hosts/brute_hosts
modules load recon/domains-hosts/brute_hosts
options set SOURCE alvo.com
run
show hosts
```

- **Resultado Esperado:** O framework realizará ataques de força bruta no DNS (via dicionário) para identificar hosts ativos. Os resultados (nomes de host e endereços IP) serão automaticamente inseridos na tabela `hosts` do banco de dados do workspace `auditoria_nuvem`, prontos para serem utilizados por outros módulos de geolocalização ou busca de e-mails.

## 1.3 OWASP Amass — v5.1.1 { #13-owasp-amass }

<span class="tool-tag">osint</span> <span class="tool-tag">rede</span> <span class="tool-tag">terminal</span>

**Para que serve:** Mapear subdomínios e outros ativos que uma organização expõe na internet.

| Ficha rápida | |
| --- | --- |
| Interface | Terminal |
| Licença | Livre (Apache-2.0) |
| Sistemas | Linux, Windows e macOS |
| No Kali | Já vem instalada (pacote `amass`) |
| Site oficial | [owasp.org/projects/amass](https://owasp.org/projects/amass) |
| Documentação | [owasp-amass.github.io/docs](https://owasp-amass.github.io/docs/) |

??? info "Como funciona"

    O OWASP Amass é uma ferramenta desenvolvida em linguagem Go, arquitetada para o mapeamento profundo da superfície de ataque e descoberta de ativos em redes externas. Diferente de *scripts* de enumeração simples, o Amass estrutura os dados coletados utilizando um banco de dados de grafos, o que permite a análise relacional entre domínios, endereços IP e provedores de hospedagem.

    Em baixo nível, a ferramenta implementa técnicas heurísticas, incluindo consultas a dezenas de APIs de *Threat Intelligence*, *scraping* de mecanismos de busca, análise de *Certificate Transparency* (CT Logs), resolução recursiva de DNS, detecção de *wildcards* e permutações de nomes para inferir a existência de infraestruturas não documentadas.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Mapeamento por ASN e CIDR | Relacionar uma organização aos seus blocos de rede. |
| Enumeração ativa e passiva | Escolher entre consultar só fontes de terceiros ou também resolver nomes no DNS. |
| Verificação de apontamentos DNS | Encontrar registros incorretos e subdomínios sujeitos a *takeover*. |
| Acompanhamento contínuo | Perceber ativos novos ou alterados entre execuções. |
| Exportação visual | Levar a topologia para ferramentas como o Maltego. |

**Escolha quando:** precisar de um inventário profundo de subdomínios e acompanhar mudanças.

**Prefira outra quando:** só precisar de e-mails e de uma coleta rápida: use o [theHarvester](#11-theharvester).

**Sintaxe e Comandos Principais:**

```bash
# Enumeração estritamente passiva (sem envio de pacotes ao alvo direto)
amass enum -passive -d [dominio.com]

# Enumeração ativa com força bruta de DNS, resolução de IPs e exibição da fonte de origem
amass enum -active -d [dominio.com] -brute -ip -src

# Coleta de inteligência corporativa buscando domínios associados a um ASN específico
amass intel -asn [NUMERO_ASN]

# Identificação de novos ativos em relação a varreduras anteriores (tracking histórico)
amass track -d [dominio.com]
```

**Exemplo Prático de Aplicação:**

- **Cenário:** Em um ciclo de auditoria contínua integrada a uma esteira DevSecOps, o objetivo é mapear exaustivamente a infraestrutura da organização "alvo.com". O escopo (*White Box*) permite interação direta, e o analista necessita descobrir subdomínios subjacentes, resolver seus IPs correspondentes e armazenar a saída em um diretório específico para alimentar *pipelines* subsequentes de varredura de portas (ex: Nmap).
- **Comando Executado:**

```bash
amass enum -active -d alvo.com -brute -ip -dir ./recon_amass_alvo
```

- **Resultado Esperado:** O Amass acionará resoluções de DNS com listas de permutações e força bruta, consultará *logs* de transparência de certificados e APIs, armazenando a topologia resultante estruturada (incluindo o banco em formato JSON e *logs* de texto) dentro do diretório ./recon_amass_alvo.

## 1.4 Maltego — v4.12.1 { #14-maltego }

<span class="tool-tag">osint</span> <span class="tool-tag">interface-gráfica</span>

**Para que serve:** Visualizar em grafos as relações entre pessoas, domínios, endereços e outras entidades.

| Ficha rápida | |
| --- | --- |
| Interface | Gráfica |
| Licença | Comercial (proprietária; plano Basic gratuito) |
| Sistemas | Linux, Windows e macOS |
| No Kali | Instalação avulsa (pacote `maltego`) |
| Site oficial | [maltego.com](https://www.maltego.com/) |
| Documentação | [docs.maltego.com](https://docs.maltego.com/en/support/home) |

!!! info "Instalação avulsa: não vem por padrão no Kali"

    1. Atualize a lista de pacotes e instale:

        ```bash
        sudo apt update
        sudo apt install -y maltego
        ```

    2. Abra o programa:

        ```bash
        maltego
        ```

    3. Na primeira execução, siga o assistente de ativação, que exige uma conta Maltego.

    4. Opcional: para criar *transforms*, instale o SDK atual, um pacote Python separado, em um ambiente virtual. O `maltego-trx`, citado na sintaxe abaixo, é o SDK anterior e foi arquivado em 2026:

        ```bash
        python3 -m venv ~/maltego-transforms
        source ~/maltego-transforms/bin/activate
        pip install maltego-transforms
        ```

    Fontes: [kali.org/tools/maltego](https://www.kali.org/tools/maltego/) e [Maltego Transforms SDK](https://github.com/MaltegoTech/maltego-transforms).

??? info "Como funciona"

    O Maltego é uma plataforma de mineração de dados e análise de vínculos (*link analysis*), desenvolvida em Java, com arquitetura primariamente orientada a uma interface gráfica de grafos relacionais. Sua operação ocorre por meio de entidades (nós) que são submetidas a "transformações" (*transforms*).

    Em baixo nível, um *transform* é um código (frequentemente em Python) executado localmente ou em servidores de terceiros (TAS - *Transform Application Server*), encarregado de realizar consultas estruturadas via APIs a bases de dados públicas e privadas (ex: registros WHOIS, Shodan, redes sociais e inteligência de ameaças).

    O retorno de dados em formato XML é instantaneamente renderizado em um grafo direcionado, permitindo ao analista correlacionar dezenas de milhares de artefatos de infraestrutura de TI, e identificar interdependências ocultas durante a modelagem de ameaças.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Mapa visual | Ver topologias, domínios, ASNs e relações de confiança em um grafo. |
| Coletas paralelas | Reunir várias informações a partir de um único ponto de partida. |
| *Transform Hub* | Acrescentar fontes como VirusTotal, AlienVault OTX e MITRE ATT&CK. |
| Agrupamento e análise | Encontrar padrões em grandes volumes de entidades. |

**Escolha quando:** quiser explorar relações de forma visual.

**Prefira outra quando:** quiser automatizar a coleta em muitas fontes: use o [SpiderFoot](#15-spiderfoot).

**Sintaxe e Comandos Principais:** Apesar de sua natureza inerentemente gráfica, o fluxo de inicialização e o desenvolvimento de módulos customizados (*transforms*) em sistemas *Unix-like* podem ser manipulados via terminal:

```bash
# Inicialização do processo principal da interface gráfica
maltego

# Criação de um projeto base para desenvolvimento de transforms customizados em Python
maltego-trx start [nome_do_projeto]

# Execução local de um transform customizado para validação de saída
python3 project.py local [nome_do_transform] [valor_da_entidade]
```

**Exemplo Prático de Aplicação:**

- **Cenário:** Durante o reconhecimento de um domínio corporativo de uma organização, a equipe de cibersegurança necessita correlacionar a infraestrutura pública com possíveis credenciais vazadas e identificar relações societárias expostas que possam servir como vetores para campanhas de *phishing* ou comprometimento de contas (*Account Takeover*).
- **Execução Prática:** O analista insere a entidade Domain com o valor "alvo.com" no centro do grafo. Em seguida, seleciona o nó e executa simultaneamente as transformações To Email address [theHarvester] e To DNS Name [Find sub-domains]. Selecionando as entidades de e-mail resultantes, executa o *transform* To Breach [Have I Been Pwned].
- **Resultado Esperado:** O sistema renderizará uma árvore visual ramificando o domínio primário em diversos subdomínios e endereços de e-mail funcionais. Adicionalmente, conectará os e-mails a nós que representam incidentes de vazamento de dados documentados (com datas e tipos de dados expostos), fornecendo insumos empíricos e imediatos para a continuidade da auditoria de segurança.

## 1.5 SpiderFoot — v4.0 { #15-spiderfoot }

<span class="tool-tag">osint</span> <span class="tool-tag">interface-gráfica</span> <span class="tool-tag">automação</span>

**Para que serve:** Automatizar pesquisas em muitas fontes abertas a partir de um domínio, IP, e-mail ou nome.

| Ficha rápida | |
| --- | --- |
| Interface | Web e terminal |
| Licença | Livre (MIT) |
| Sistemas | Linux (outros: não confirmado) |
| No Kali | Já vem instalada (pacote `spiderfoot`) |
| Site oficial | [github.com/smicallef/spiderfoot](https://github.com/smicallef/spiderfoot) |
| Documentação | [README do projeto](https://github.com/smicallef/spiderfoot#readme) |

!!! warning "Projeto sem atualizações recentes"
    O SpiderFoot não recebe mudanças no repositório desde novembro de 2023, e a versão 4.0 é de 2022 (verificado em novembro de 2026). A ferramenta continua no conjunto padrão do Kali, mas módulos que dependem de APIs externas podem falhar. Alternativa em desenvolvimento ativo: [BBOT](https://github.com/blacklanternsecurity/bbot).

??? info "Como funciona"

    O SpiderFoot é uma ferramenta de automação de inteligência de fontes abertas (OSINT) desenvolvida em Python, projetada para integrar e correlacionar dados de mais de 200 fontes distintas. Sua arquitetura é orientada a eventos e baseada em módulos: cada dado coletado (ex: um endereço IP) é tratado como um evento que pode disparar automaticamente outros módulos (ex: geolocalização ou verificação de *reputation*).

    Em baixo nível, a ferramenta gerencia requisições assíncronas para APIs de terceiros e realiza *web scraping* para compilar um grafo de informações sobre domínios, sub-redes, e-mails e nomes de usuário, minimizando o esforço manual de correlação de dados brutos.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Varreduras recursivas | Descobrir novos ativos automaticamente a partir dos já encontrados. |
| Integração com APIs | Consultar serviços como Shodan, Censys e VirusTotal. |
| Interface web | Ver gráficos de relacionamento e tabelas no navegador. |
| Monitoramento contínuo | Perceber mudanças na superfície exposta. |

**Escolha quando:** quiser automatizar pesquisas e ver os resultados no navegador.

**Prefira outra quando:** quiser escolher cada módulo da pesquisa: use o [Recon-ng](#12-recon-ng).

**Sintaxe e Comandos Principais:**

```bash
# Inicialização do servidor para acesso via interface gráfica (padrão: 127.0.0.1:5001)
spiderfoot -l 127.0.0.1:5001

# Execução via CLI: listar todos os módulos de coleta disponíveis
spiderfoot -M

# Iniciar um scan via CLI em um alvo específico com módulos selecionados e saída em CSV
spiderfoot -s alvo.com -m sfp_s3bucket,sfp_whois,sfp_googlemaps -o csv > resultados_recon.csv
```

**Exemplo Prático de Aplicação:**

- **Cenário:** Um analista de infraestrutura precisa identificar buckets S3 da Amazon Web Services (AWS) que possam estar associados ao domínio "alvo.com" e verificar se há exposição de dados sensíveis ou arquivos de configuração críticos.
- **Execução Prática:** O analista inicia o SpiderFoot, seleciona o alvo e ativa especificamente o módulo sfp_s3bucket.
- **Resultado Esperado:** O SpiderFoot realizará buscas exaustivas por nomes de buckets que sigam o padrão do domínio alvo. Caso identificados, o analista poderá verificar se o acesso público está habilitado, prevenindo um potencial vazamento de dados antes que seja explorado por agentes maliciosos.
