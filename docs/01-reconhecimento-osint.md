---
description: "Ferramentas de OSINT para reunir informações públicas sobre domínios, e-mails e organizações: para que servem e quando usar cada uma."
revisado: 2026-12-22
---

# 1. Reconhecimento Passivo e OSINT

Reúne ferramentas que buscam e organizam informações públicas (OSINT) sobre domínios, e-mails e organizações. Administradores as usam para conhecer a própria exposição, e também servem a auditorias e estudo. theHarvester faz coletas rápidas, Amass aprofunda subdomínios, Recon-ng e SpiderFoot automatizam pesquisas, Maltego mostra relações em grafo e DNSRecon confere registros DNS. Algumas opções, indicadas nas fichas, fazem consultas ativas.

<!-- gerado: tabela -->

| Ferramenta | Para que serve | Destaca-se em | Interface | Licença | No Kali |
| --- | --- | --- | --- | --- | --- |
| [theHarvester](#11-theharvester) | Coletar e-mails, subdomínios e endereços IP de um domínio em fontes públicas. | Coleta inicial de e-mails, subdomínios e IPs de um domínio; escopo: camada 7, fontes públicas e APIs | Terminal | Livre (GPL-2.0) | Já vem instalada |
| [Recon-ng](#12-recon-ng) | Reunir e organizar pesquisas em fontes abertas, com módulos e banco de dados próprio. | Centralizar e correlacionar descobertas por *workspace*; escopo: *Framework* modular com banco SQLite | Terminal | Livre (GPL-3.0) | Já vem instalada |
| [Amass](#13-owasp-amass) | Mapear subdomínios e outros ativos que uma organização expõe na internet. | Inventário profundo de subdomínios e ativos; escopo: superfície externa: DNS, ASN e *CT logs* | Terminal | Livre (Apache-2.0) | Já vem instalada |
| [Maltego](#14-maltego) | Visualizar em grafos as relações entre pessoas, domínios, endereços e outras entidades. | Correlacionar entidades e visualizar relações; escopo: análise de vínculos em grafo | Gráfica | Comercial (proprietária; plano Basic gratuito) | [Instalação avulsa](#14-maltego) |
| [SpiderFoot](#15-spiderfoot) | Automatizar pesquisas em muitas fontes abertas a partir de um domínio, IP, e-mail ou nome. | Varreduras recursivas e monitoramento contínuo; escopo: automação OSINT orientada a eventos | Web e terminal | Livre (MIT) | Já vem instalada |
| [DNSRecon](#16-dnsrecon) | Consultar e conferir os registros DNS de um domínio. | Consulta detalhada de registros DNS; escopo: servidores de nomes, registros e transferência de zona | Terminal | Livre (GPL-2.0) | Já vem instalada |

<!-- /gerado -->

## 1.1 theHarvester <span class="tool-version">v4.11.1</span> { #11-theharvester data-toc-label="1.1 theHarvester" }

<span class="tool-tag">osint</span> <span class="tool-tag">terminal</span>

**Para que serve:** Coletar e-mails, subdomínios e endereços IP de um domínio em fontes públicas.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Coleta inicial de e-mails, subdomínios e IPs de um domínio; escopo: camada 7, fontes públicas e APIs |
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

**Atenção:** Várias fontes exigem chaves de API; os resultados precisam de validação.

**Sintaxe e Comandos Principais:**

```bash
# Sintaxe básica para pesquisa passiva
theHarvester -d <dominio> -b <fonte_ou_all> -l <limite>

# Sintaxe para execução abrangente com exportação de dados
theHarvester -d <dominio> -b all -l 500 -f <arquivo>
```

**Exemplo de uso:**

**Situação:** Conferir o que fontes públicas mostram sobre um domínio seu.

```bash
theHarvester -d site.example -b all -l 500 -f resultado_inicial
```

**O que observar:** A lista de subdomínios, endereços IP e e-mails encontrados, também salva em XML e JSON; confirme cada item, porque as fontes podem estar desatualizadas.

**Veja também:** [Recon-ng](#12-recon-ng) (alternativa: pesquisas modulares com banco próprio) · [SpiderFoot](#15-spiderfoot) (alternativa: coleta automática com interface web) · [Maltego](#14-maltego) (complemento: mostra as relações em grafo)

## 1.2 Recon-ng <span class="tool-version">v5.1.2</span> { #12-recon-ng data-toc-label="1.2 Recon-ng" }

<span class="tool-tag">osint</span> <span class="tool-tag">terminal</span> <span class="tool-tag">automação</span>

**Para que serve:** Reunir e organizar pesquisas em fontes abertas, com módulos e banco de dados próprio.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Centralizar e correlacionar descobertas por *workspace*; escopo: *Framework* modular com banco SQLite |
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

**Atenção:** Alguns módulos geram consultas ativas, como a força bruta de DNS.

**Sintaxe e Comandos Principais:**

```bash
# Inicialização do framework
recon-ng
```

```text title="Console do recon-ng"
# Gerenciamento de espaços de trabalho (workspaces)
workspaces create <projeto>
workspaces list

# Instalação e carregamento de módulos via Marketplace
marketplace install <modulo>
modules load <modulo>

# Configuração de chaves de API (ex: Shodan, Virustotal)
keys add <api> <chave_de_api>

# Execução de fluxo de trabalho (exemplo: busca de hosts)
info              # Exibe opções do módulo carregado
options set SOURCE <alvo>
run
```

**Exemplo de uso:**

**Situação:** Procurar subdomínios de um domínio seu e guardar os resultados em um espaço de trabalho.

```text title="Console do recon-ng"
workspaces create auditoria_propria
marketplace install recon/domains-hosts/brute_hosts
modules load recon/domains-hosts/brute_hosts
options set SOURCE site.example
run
show hosts
```

**O que observar:** A tabela `hosts`, com nomes e endereços encontrados; este módulo faz consultas DNS ativas.

**Veja também:** [theHarvester](#11-theharvester) (alternativa: coleta rápida de e-mails e subdomínios) · [Amass](#13-owasp-amass) (alternativa: inventário mais profundo de subdomínios) · [Maltego](#14-maltego) (complemento: mostra as relações em grafo)

## 1.3 OWASP Amass <span class="tool-version">v5.1.3</span> { #13-owasp-amass data-toc-label="1.3 Amass" }

<span class="tool-tag">osint</span> <span class="tool-tag">rede</span> <span class="tool-tag">terminal</span>

**Para que serve:** Mapear subdomínios e outros ativos que uma organização expõe na internet.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Inventário profundo de subdomínios e ativos; escopo: superfície externa: DNS, ASN e *CT logs* |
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
| Enumeração ativa e passiva | Escolher entre o modo passivo, que é o padrão, e o ativo, que também tenta transferências de zona e leitura de certificados. |
| Força bruta e variações de nomes | Encontrar subdomínios que as fontes públicas não mostram. |
| Acompanhamento contínuo | Perceber ativos novos ou alterados entre execuções. |
| Exportação visual | Ver a topologia em uma página HTML ou levá-la ao Gephi e ao Graphviz. |

**Escolha quando:** precisar de um inventário profundo de subdomínios e acompanhar mudanças.

**Prefira outra quando:** só precisar de e-mails e de uma coleta rápida: use o [theHarvester](#11-theharvester).

**Atenção:** O modo ativo interage com a infraestrutura do alvo; exige escopo autorizado. No Kali, a primeira execução baixa dados extras (libpostal) e pede a senha do `sudo`.

**Sintaxe e Comandos Principais:**

```bash
# Enumeração passiva, que é o modo padrão desde a versão 5
amass enum -d <dominio>

# Enumeração ativa com força bruta de DNS
amass enum -active -d <dominio> -brute

# Exibição dos nomes encontrados, com seus endereços IP
amass subs -names -ip -d <dominio>

# Enumeração a partir de um ASN específico
amass enum -asn <asn> -d <dominio>

# Identificação de novos ativos em relação a varreduras anteriores (tracking histórico)
amass track -d <dominio>
```

**Exemplo de uso:**

**Situação:** Levantar, no modo passivo, os subdomínios de um domínio seu.

```bash
amass enum -d site.example
amass subs -names -d site.example
```

**O que observar:** O primeiro comando mostra o andamento e o segundo, a lista de nomes; compare com os subdomínios que você conhece para achar ativos esquecidos.

**Veja também:** [SpiderFoot](#15-spiderfoot) (alternativa: pesquisa automática em muitas fontes) · [Nmap](02-enumeracao-mapeamento-rede.md#21-nmap-network-mapper) (complemento: mostra portas e serviços) · [DNSRecon](#16-dnsrecon) (complemento: detalha os registros DNS)

## 1.4 Maltego <span class="tool-version">v4.15.0</span> { #14-maltego data-toc-label="1.4 Maltego" }

<span class="tool-tag">osint</span> <span class="tool-tag">interface-gráfica</span>

**Para que serve:** Visualizar em grafos as relações entre pessoas, domínios, endereços e outras entidades.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Correlacionar entidades e visualizar relações; escopo: análise de vínculos em grafo |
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

    4. Opcional: para criar *transforms*, instale o SDK atual, um pacote Python separado, em um ambiente virtual. O SDK anterior, `maltego-trx`, foi arquivado em 2026:

        ```bash
        python3 -m venv ~/maltego-transforms
        source ~/maltego-transforms/bin/activate
        pip install maltego-transforms
        ```

    Fontes: [kali.org/tools/maltego](https://www.kali.org/tools/maltego/) e [Maltego Transforms SDK](https://github.com/MaltegoTech/maltego-transforms).

??? info "Como funciona"

    O Maltego é uma plataforma de mineração de dados e análise de vínculos (*link analysis*), desenvolvida em Java, com arquitetura primariamente orientada a uma interface gráfica de grafos relacionais. Sua operação ocorre por meio de entidades (nós) que são submetidas a "transformações" (*transforms*).

    Em baixo nível, um *transform* é um código (frequentemente em Python) executado localmente ou em servidores de terceiros (TAS - *Transform Application Server*), encarregado de realizar consultas estruturadas via APIs a bases de dados públicas e privadas (ex: registros WHOIS, Shodan, redes sociais e inteligência de ameaças).

    O retorno aparece em um grafo direcionado, no qual o analista relaciona artefatos de infraestrutura de TI e identifica interdependências.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Mapa visual | Ver topologias, domínios, ASNs e relações de confiança em um grafo. |
| Coletas paralelas | Reunir várias informações a partir de um único ponto de partida. |
| *Transform Hub* | Acrescentar fontes como VirusTotal, AlienVault OTX e MITRE ATT&CK. |
| Agrupamento e análise | Encontrar padrões em grandes volumes de entidades. |

**Escolha quando:** quiser explorar relações de forma visual.

**Prefira outra quando:** quiser automatizar a coleta em muitas fontes: use o [SpiderFoot](#15-spiderfoot).

**Atenção:** *Transforms* podem rodar em servidores de terceiros, que recebem as consultas.

**Sintaxe e Comandos Principais:** Apesar de sua natureza inerentemente gráfica, o fluxo de inicialização e o desenvolvimento de módulos customizados (*transforms*) em sistemas *Unix-like* podem ser manipulados via terminal:

```bash
# Inicialização do processo principal da interface gráfica
maltego

# Criação de um projeto base para transforms customizados em Python (SDK maltego-transforms)
maltego-transforms start <projeto>

# Na pasta do projeto: servidor local de transforms (padrão: 127.0.0.1:3000)
python project.py
```

**Exemplo de uso:**

**Situação:** Ver em um grafo as relações de um domínio seu.

```bash
maltego
```

**O que observar:** Ao inserir uma entidade *Domain* e executar transformações, o grafo mostra subdomínios, e-mails e outros itens ligados a ela.

**Veja também:** [Recon-ng](#12-recon-ng) (alternativa: pesquisas no terminal com banco próprio) · [Amass](#13-owasp-amass) (complemento: inventário de subdomínios) · [BloodHound](06-pos-exploracao-escalonamento.md#63-bloodhound) (complemento: relações do *Active Directory* em grafo)

## 1.5 SpiderFoot <span class="tool-version">v4.0</span> { #15-spiderfoot data-toc-label="1.5 SpiderFoot" }

<span class="tool-tag">osint</span> <span class="tool-tag">interface-gráfica</span> <span class="tool-tag">automação</span>

**Para que serve:** Automatizar pesquisas em muitas fontes abertas a partir de um domínio, IP, e-mail ou nome.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Varreduras recursivas e monitoramento contínuo; escopo: automação OSINT orientada a eventos |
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

**Atenção:** Execuções amplas geram grande volume de dados para triagem.

**Sintaxe e Comandos Principais:**

```bash
# Inicialização do servidor para acesso via interface gráfica (padrão: 127.0.0.1:5001)
spiderfoot -l 127.0.0.1:5001

# Execução via CLI: listar todos os módulos de coleta disponíveis
spiderfoot -M

# Iniciar um scan via CLI em um alvo específico com módulos selecionados e saída em CSV
spiderfoot -s site.example -m sfp_s3bucket,sfp_whois,sfp_googlemaps -o csv > resultados_recon.csv
```

**Exemplo de uso:**

**Situação:** Iniciar a interface web para pesquisar um domínio seu.

```bash
spiderfoot -l 127.0.0.1:5001
```

**O que observar:** Em `http://127.0.0.1:5001`, crie uma varredura e acompanhe os resultados por tipo de dado e nos gráficos de relacionamento.

**Veja também:** [Maltego](#14-maltego) (alternativa: exploração visual em grafo) · [theHarvester](#11-theharvester) (alternativa: coleta rápida no terminal) · [Amass](#13-owasp-amass) (complemento: inventário profundo de subdomínios)

## 1.6 DNSRecon <span class="tool-version">v1.7.0</span> { #16-dnsrecon data-toc-label="1.6 DNSRecon" }

<span class="tool-tag">osint</span> <span class="tool-tag">rede</span> <span class="tool-tag">terminal</span>

**Para que serve:** Consultar e conferir os registros DNS de um domínio.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Consulta detalhada de registros DNS; escopo: servidores de nomes, registros e transferência de zona |
| Interface | Terminal |
| Licença | Livre (GPL-2.0) |
| Sistemas | Linux (outros: não confirmado) |
| No Kali | Já vem instalada (pacote `dnsrecon`) |
| Site oficial | [github.com/darkoperator/dnsrecon](https://github.com/darkoperator/dnsrecon) |
| Documentação | [Wiki do projeto](https://github.com/darkoperator/dnsrecon/wiki) |

??? info "Como funciona"

    O DNSRecon é uma ferramenta em Python que reúne, em um só comando, as consultas mais comuns ao DNS: servidores de nomes, endereços, e-mail, textos e serviços (SRV). Ela também verifica se os servidores permitem transferência de zona e se o domínio responde a qualquer nome (*wildcard*).

    Outros tipos de consulta são a pesquisa reversa em uma faixa de endereços, a busca de nomes com uma lista de palavras e a consulta aos certificados publicados no crt.sh. Os resultados podem ser salvos em JSON, XML, CSV ou SQLite.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Registros gerais | Ver os registros SOA, NS, A, AAAA, MX e SRV de um domínio. |
| Transferência de zona | Conferir se algum servidor entrega a zona inteira, o que é uma falha de configuração. |
| Consulta reversa | Descobrir os nomes ligados a uma faixa de endereços. |
| Busca por lista de nomes | Encontrar subdomínios a partir de uma lista de palavras. |
| Certificados | Procurar nomes em certificados publicados no crt.sh. |
| Saída estruturada | Guardar os resultados em JSON, XML, CSV ou SQLite. |

**Escolha quando:** quiser ver em detalhes os registros DNS de um domínio.

**Prefira outra quando:** precisar de um inventário amplo de subdomínios: use o [Amass](#13-owasp-amass).

**Atenção:** As consultas chegam aos servidores DNS do domínio.

**Sintaxe e Comandos Principais:**

```bash
# Registros gerais de um domínio
dnsrecon -d <dominio> -t std

# Verificação de transferência de zona
dnsrecon -d <dominio> -t axfr

# Consulta reversa em uma faixa de endereços
dnsrecon -r <rede>

# Resultado salvo em JSON
dnsrecon -d <dominio> -j <resultado.json>
```

**Exemplo de uso:**

**Situação:** Conferir os registros DNS de um domínio seu.

```bash
dnsrecon -d site.example -t std
```

**O que observar:** Os servidores de nomes, os endereços e os registros de e-mail e de serviços; registros que você não reconhece ou que apontam para serviços desativados merecem correção.

**Veja também:** [theHarvester](#11-theharvester) (alternativa: coleta de e-mails e subdomínios em fontes públicas) · [Nmap](02-enumeracao-mapeamento-rede.md#21-nmap-network-mapper) (complemento: mostra portas e serviços)
