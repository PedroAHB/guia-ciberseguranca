---
description: "Ferramentas para encontrar vulnerabilidades e configurações inseguras em sistemas e servidores: para que servem e quando usar cada uma."
---

# 3. Análise de Vulnerabilidades

Reúne ferramentas que procuram vulnerabilidades conhecidas e configurações inseguras em sistemas, redes e servidores web. São usadas em auditorias, conformidade e rotinas de correção. Nessus e OpenVAS gerenciam varreduras completas, um comercial e outro aberto; Nuclei faz verificações rápidas com modelos; Nikto se concentra em servidores web; e SSLyze confere a configuração TLS.

| Ferramenta | Para que serve | Destaca-se em | Interface | Licença | No Kali |
| --- | --- | --- | --- | --- | --- |
| [Nuclei](#31-nuclei) | Procurar vulnerabilidades e configurações inseguras conhecidas com modelos prontos ou personalizados. | Verificações rápidas e automatizadas em esteiras CI/CD; escopo: camada 7 e protocolos de rede, via *templates* YAML | Terminal | Livre (MIT) | Já vem instalada |
| [Nessus](#32-nessus) | Analisar vulnerabilidades e conformidade em sistemas, com produto comercial e interface web. | Conformidade (CIS, PCI-DSS) e varreduras com credenciais; escopo: rede e auditoria autenticada do sistema | Web | Comercial (proprietária; edição Essentials gratuita) | [Instalação avulsa](#32-nessus) |
| [OpenVAS/GVM](#33-openvas-greenbone-vulnerability-management) | Gerenciar varreduras de vulnerabilidades com plataforma de código aberto e interface web. | Gestão de vulnerabilidades *open source* com varreduras autenticadas; escopo: arquitetura de serviços com feed comunitário | Web | Livre (GPL-2.0 no *scanner*; AGPL-3.0 no gvmd e no gsad) | [Instalação avulsa](#33-openvas-greenbone-vulnerability-management) |
| [Nikto](#34-nikto) | Verificar falhas de configuração e arquivos inseguros em servidores web. | Encontrar falhas de configuração triviais em servidores web; escopo: servidores HTTP/HTTPS | Terminal | Livre no código (GPL-3.0); base de dados com termos próprios | Já vem instalada |
| [SSLyze](#35-sslyze) | Verificar a configuração TLS de servidores, como certificado, protocolos e cifras. | Verificação rápida de TLS; escopo: certificado, protocolos, cifras e falhas conhecidas | Terminal | Livre (AGPL-3.0) | Já vem instalada |

## 3.1 Nuclei — v3.11.0 { #31-nuclei }

<span class="tool-tag">vulnerabilidades</span> <span class="tool-tag">web</span> <span class="tool-tag">terminal</span> <span class="tool-tag">automação</span>

**Para que serve:** Procurar vulnerabilidades e configurações inseguras conhecidas com modelos prontos ou personalizados.

| Ficha rápida | |
| --- | --- |
| Interface | Terminal |
| Licença | Livre (MIT) |
| Sistemas | Linux, Windows e macOS |
| No Kali | Já vem instalada (pacote `nuclei`) |
| Site oficial | [projectdiscovery.io/nuclei](https://projectdiscovery.io/nuclei) |
| Documentação | [docs.projectdiscovery.io](https://docs.projectdiscovery.io/opensource/nuclei/overview) |

??? info "Como funciona"

    Desenvolvido em linguagem Go pela ProjectDiscovery, o Nuclei é um motor de varredura de vulnerabilidades arquitetado sobre um modelo de execução declarativo baseado em *templates* YAML. Diferente de *scanners* tradicionais que operam primariamente via *banner grabbing* ou heurísticas fechadas, o Nuclei executa requisições HTTP, TCP, DNS e SSL exatas e customizadas, analisando as respostas contra padrões de expressões regulares (RegEx) ou *matchers* lógicos definidos pela comunidade.

    Essa abordagem de baixo nível (enviando o *payload* exato da exploração) reduz drasticamente a taxa de falsos positivos. Devido à sua altíssima concorrência e capacidade de saída em formatos estruturados (JSON), é amplamente adotado em *pipelines* de Integração e Entrega Contínuas (CI/CD) para testes de regressão de segurança.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Execução concorrente | Verificar muitos sistemas ao mesmo tempo. |
| Modelos em YAML | Transformar rapidamente novas CVEs em verificações, com modelos prontos ou próprios. |
| Vários protocolos | Verificar TCP, HTTP, DNS, SSL e outros com a mesma ferramenta. |
| Filtros de execução | Executar só o necessário, por tema, severidade, autor ou diretório. |

**Escolha quando:** quiser verificações rápidas e automatizadas com modelos.

**Prefira outra quando:** precisar de varreduras autenticadas e relatórios de conformidade: use o [Nessus](#32-nessus).

**Atenção:** *Templates* enviam requisições reais; filtre por *tags* e severidade.

**Sintaxe e Comandos Principais:**

```bash
# Atualização do motor de templates oficial da comunidade (recomendado antes de qualquer uso)
nuclei -ut

# Varredura básica de um único alvo utilizando todos os templates padrão
nuclei -u [https://alvo.com]

# Varredura massiva a partir de um arquivo de IPs/Domínios exportando os resultados para JSON
nuclei -l [hosts.txt] -json-export [resultados.json]

# Varredura focada estritamente em vulnerabilidades críticas e altas (CVEs e exposições)
nuclei -u [alvo.com] -tags cve,exposure -severity critical,high
```

**Exemplo de uso:**

**Situação:** Verificar um ambiente de testes seu, com foco em configurações e CVEs.

```bash
nuclei -u https://staging.site.example -tags config,cve -severity critical,high,medium -o relatorio_nuclei.txt
```

**O que observar:** Cada linha traz o modelo acionado, a severidade e o endereço; confirme manualmente antes de tratar como falha.

## 3.2 Nessus — v10.12.1 { #32-nessus }

<span class="tool-tag">vulnerabilidades</span> <span class="tool-tag">rede</span> <span class="tool-tag">interface-gráfica</span>

**Para que serve:** Analisar vulnerabilidades e conformidade em sistemas, com produto comercial e interface web.

| Ficha rápida | |
| --- | --- |
| Interface | Web |
| Licença | Comercial (proprietária; edição Essentials gratuita) |
| Sistemas | Linux, Windows e macOS |
| No Kali | Instalação avulsa (pacote `.deb` da Tenable) |
| Site oficial | [tenable.com/products/nessus](https://www.tenable.com/products/nessus) |
| Documentação | [docs.tenable.com/nessus](https://docs.tenable.com/nessus/) |

!!! info "Instalação avulsa: não vem por padrão no Kali"

    1. Baixe o pacote `.deb` para Debian/Kali (amd64) em [tenable.com/downloads/nessus](https://www.tenable.com/downloads/nessus) e confira o *checksum* informado na página.

    2. Na pasta do download, instale o pacote, trocando o nome pelo do arquivo baixado:

        ```bash
        sudo dpkg -i Nessus-<versao>_amd64.deb
        ```

    3. Inicie o serviço:

        ```bash
        sudo systemctl start nessusd
        ```

    4. Acesse `https://localhost:8834`, escolha a edição e informe o código de ativação. A edição gratuita é a [Nessus Essentials](https://www.tenable.com/products/nessus/nessus-essentials).

    5. Crie o usuário administrador e aguarde o *download* dos *plugins* antes da primeira varredura.

    Fonte: [documentação da Tenable](https://docs.tenable.com/nessus/Content/InstallNessusLinux.htm).

??? info "Como funciona"

    O Nessus, desenvolvido pela Tenable, é uma solução proprietária de varredura de vulnerabilidades amplamente consolidada como padrão na indústria corporativa. Em baixo nível, opera de forma arquiteturalmente análoga ao OpenVAS (que derivou de seu código *open-source* original), utilizando um motor que executa dezenas de milhares de *plugins* compilados, escritos na linguagem NASL (*Nessus Attack Scripting Language*).

    Sua distinção técnica principal reside na curadoria estrita e na telemetria global de suas assinaturas, o que lhe confere um índice de falsos positivos significativamente menor que as alternativas gratuitas. A ferramenta é projetada não apenas para inferência probabilística de CVEs via rede, mas fundamentalmente para a auditoria determinística do estado interno do sistema operacional.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Varreduras autenticadas | Avaliar por dentro a configuração de sistemas Windows e Linux. |
| Auditoria de conformidade | Comparar sistemas com referências como CIS, DISA STIG, HIPAA e PCI-DSS. |
| Equipamentos de rede | Incluir *switches*, roteadores e *appliances* de segurança na análise. |
| Relatórios priorizados | Decidir o que corrigir primeiro, com base no risco (VPR). |

**Escolha quando:** precisar de conformidade e relatórios em um produto comercial.

**Prefira outra quando:** quiser uma plataforma de código aberto: use o [OpenVAS](#33-openvas-greenbone-vulnerability-management).

**Atenção:** Solução proprietária; varreduras autenticadas exigem credenciais dedicadas.

**Sintaxe e Comandos Principais:** Sendo uma plataforma *Enterprise* cuja operação interativa ocorre primariamente através de sua interface gráfica (GUI), a interação via terminal no Kali Linux restringe-se ao controle do *daemon* e manutenção do *backend*:

```bash
# Inicialização do daemon do Nessus (acesso padrão: https://127.0.0.1:8834)
sudo systemctl start nessusd

# Habilitação do serviço para inicialização contínua junto ao boot do SO
sudo systemctl enable nessusd

# Atualização manual do banco de dados de plugins (útil para redes air-gapped)
sudo /opt/nessus/sbin/nessuscli update
```

**Exemplo de uso:**

**Situação:** Iniciar o serviço para avaliar máquinas do seu laboratório.

```bash
sudo systemctl start nessusd
```

**O que observar:** Em `https://localhost:8834`, crie uma varredura a partir de um modelo e veja os resultados agrupados por severidade e por máquina.

## 3.3 OpenVAS (Greenbone Vulnerability Management) — GVM v26.34 { #33-openvas-greenbone-vulnerability-management }

<span class="tool-tag">vulnerabilidades</span> <span class="tool-tag">rede</span> <span class="tool-tag">interface-gráfica</span>

**Para que serve:** Gerenciar varreduras de vulnerabilidades com plataforma de código aberto e interface web.

| Ficha rápida | |
| --- | --- |
| Interface | Web |
| Licença | Livre (GPL-2.0 no *scanner*; AGPL-3.0 no gvmd e no gsad) |
| Sistemas | Linux |
| No Kali | Instalação avulsa (pacote `gvm`) |
| Site oficial | [openvas.org](https://www.openvas.org/) |
| Documentação | [greenbone.github.io/docs](https://greenbone.github.io/docs/latest/) |

!!! info "Instalação avulsa: não vem por padrão no Kali"

    1. Atualize a lista de pacotes e instale:

        ```bash
        sudo apt update
        sudo apt install -y gvm
        ```

    2. Execute a configuração inicial e **anote a senha do usuário `admin`**, exibida ao final. A etapa baixa os *feeds* e pode demorar:

        ```bash
        sudo gvm-setup
        ```

    3. Confira a instalação:

        ```bash
        sudo gvm-check-setup
        ```

    4. Inicie os serviços e acesse `https://127.0.0.1:9392`:

        ```bash
        sudo gvm-start
        ```

    5. Antes da primeira varredura, confirme em *Administration > Feed Status* que os *feeds* terminaram de carregar.

    Fontes: [kali.org/tools/gvm](https://www.kali.org/tools/gvm/) e [guia da Greenbone para Kali](https://greenbone.github.io/docs/latest/22.4/kali/index.html).

??? info "Como funciona"

    O OpenVAS (*Open Vulnerability Assessment System*) é um *framework* corporativo de código aberto destinado ao gerenciamento centralizado de vulnerabilidades. Em baixo nível, não consiste em um executável isolado, mas sim em uma arquitetura baseada em múltiplos serviços: um processo gerenciador (gvmd), um servidor web para a interface de usuário (gsad) e o motor de varredura subjacente (ospd-openvas).

    O motor processa rotinas de testes denominadas *Network Vulnerability Tests* (NVTs), que são rotinas específicas desenvolvidas na linguagem NASL (*Nessus Attack Scripting Language*). Diferentemente de *scanners* que realizam apenas *banner grabbing* (inferência passiva), o OpenVAS atua de forma determinística por meio de varreduras autenticadas. Ele interage com o sistema de arquivos local do alvo via protocolos de administração (SMB, SSH, WMI) para auditar diretamente chaves de registro, permissões de diretórios e níveis de *patching* do *kernel*.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Varreduras autenticadas | Avaliar sistemas por dentro, com mais precisão. |
| Conformidade e configuração | Encontrar configurações incorretas no sistema operacional. |
| Atualização contínua | Manter as verificações em dia com o *Greenbone Community Feed*. |
| Acompanhamento e relatórios | Seguir vulnerabilidades ao longo do tempo e priorizá-las pelo CVSS. |

**Escolha quando:** quiser gerenciar vulnerabilidades com uma plataforma de código aberto.

**Prefira outra quando:** só precisar de verificações rápidas no terminal: use o [Nuclei](#31-nuclei).

**Atenção:** Exige sincronizar os feeds e validar a instalação antes do uso.

**Sintaxe e Comandos Principais:** A interação em terminal no Kali Linux é primariamente focada na gestão da infraestrutura da ferramenta, sendo a execução de varreduras conduzida pela interface web:

```bash
# 1. Sincronização mandatória dos feeds de inteligência (executada periodicamente)
sudo greenbone-feed-sync

# 2. Inicialização dos daemons e do servidor web (acesso padrão: https://127.0.0.1:9392)
sudo gvm-start

# 3. Execução de rotina de diagnóstico para validação da integridade da instalação
sudo gvm-check-setup
```

**Exemplo de uso:**

**Situação:** Iniciar os serviços para avaliar máquinas do seu laboratório.

```bash
sudo gvm-start
```

**O que observar:** Em `https://127.0.0.1:9392`, crie um alvo e uma tarefa; o relatório lista vulnerabilidades com a nota CVSS e a correção sugerida.

## 3.4 Nikto — v2.6.0 { #34-nikto }

<span class="tool-tag">web</span> <span class="tool-tag">vulnerabilidades</span> <span class="tool-tag">terminal</span>

**Para que serve:** Verificar falhas de configuração e arquivos inseguros em servidores web.

| Ficha rápida | |
| --- | --- |
| Interface | Terminal |
| Licença | Livre no código (GPL-3.0); base de dados com termos próprios |
| Sistemas | Linux, outros Unix e Windows |
| No Kali | Já vem instalada (pacote `nikto`) |
| Site oficial | [github.com/sullo/nikto](https://github.com/sullo/nikto) |
| Documentação | [Wiki do projeto](https://github.com/sullo/nikto/wiki) |

??? info "Como funciona"

    Desenvolvido em linguagem Perl e fundamentado na biblioteca de rede *LibWhisker*, o Nikto é um *scanner* de código aberto projetado estritamente para a auditoria infraestrutural de servidores HTTP/HTTPS (Camada 7 do modelo OSI). Diferente de ferramentas de análise dinâmica de aplicações (DAST), que testam a lógica da aplicação em execução (buscando falhas como SQLi ou XSS), o Nikto foca na configuração do *host*.

    Em baixo nível, ele envia milhares de requisições sequenciais predefinidas, avaliando as respostas do servidor (códigos HTTP, variação no tamanho da resposta e *banners*) contra um banco de dados interno de mais de 6.700 arquivos potencialmente perigosos (ex: install.php, web.config.bak), diretórios padrão ocultos, *scripts* CGI vulneráveis e ausência de cabeçalhos de segurança essenciais (*Security Headers*). Por seu volume massivo e direto de requisições, é uma ferramenta ruidosa, projetada para identificar rapidamente *low-hanging fruits* (falhas de configuração triviais).

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Arquivos e diretórios expostos | Encontrar listagens de diretórios, *backups* e *logs* acessíveis. |
| Cabeçalhos HTTP | Conferir se o servidor usa cabeçalhos de segurança. |
| Versões desatualizadas | Identificar CMS e *frameworks* antigos. |
| Variação de requisições | Avaliar se sistemas de detecção reconhecem requisições modificadas. |
| *Proxy* e autenticação | Analisar servidores atrás de *proxy* ou com autenticação Basic e NTLM. |

**Escolha quando:** quiser conferir rapidamente a configuração de um servidor web.

**Prefira outra quando:** quiser escolher verificações por tema e severidade: use o [Nuclei](#31-nuclei).

**Atenção:** Ferramenta ruidosa, com grande volume de requisições.

**Sintaxe e Comandos Principais:**

```bash
# Varredura padrão contra a porta HTTP (80) de um domínio ou IP
nikto -h [http://alvo.com]

# Varredura forçando a comunicação via SSL/TLS (porta 443)
nikto -h [https://alvo.com] -ssl

# Varredura direcionada a arquivos interessantes, configurações padrão e divulgação de informações
# (Tuning: 1 = arquivos interessantes, 2 = configuração/arquivo padrão, 3 = divulgação de informações)
nikto -h [http://alvo.com] -Tuning 1,2,3

# Varredura abrangente com exportação estruturada do relatório em formato HTML
nikto -h [http://alvo.com] -Format htm -o [relatorio_web.html]
```

**Exemplo de uso:**

**Situação:** Conferir a configuração de um servidor web do seu laboratório.

```bash
nikto -h http://192.168.56.40 -Tuning 1,2,3 -Format txt -o relatorio_nikto.txt
```

**O que observar:** Cabeçalhos ausentes, arquivos expostos e versões antigas; cada item precisa ser confirmado.

## 3.5 SSLyze — v7.0.0 { #35-sslyze }

<span class="tool-tag">rede</span> <span class="tool-tag">vulnerabilidades</span> <span class="tool-tag">terminal</span> <span class="tool-tag">automação</span>

**Para que serve:** Verificar a configuração TLS de servidores, como certificado, protocolos e cifras.

| Ficha rápida | |
| --- | --- |
| Interface | Terminal |
| Licença | Livre (AGPL-3.0) |
| Sistemas | Linux, Windows e macOS |
| No Kali | Já vem instalada (pacote `sslyze`) |
| Site oficial | [github.com/nabla-c0d3/sslyze](https://github.com/nabla-c0d3/sslyze) |
| Documentação | [nabla-c0d3.github.io/sslyze](https://nabla-c0d3.github.io/sslyze/documentation/) |

??? info "Como funciona"

    O SSLyze é uma ferramenta de linha de comando e uma biblioteca em Python que avalia a configuração SSL/TLS de um servidor conectando-se a ele. Cada verificação é independente: versões de protocolo aceitas, conjuntos de cifras, cadeia do certificado e resistência a falhas conhecidas, como Heartbleed e ROBOT.

    O resultado é comparado com uma configuração de referência, e o código de saída muda quando o servidor não a atende, o que permite usar a ferramenta em *pipelines*. Além de HTTPS, ela analisa serviços como SMTP, LDAP, RDP e FTP.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Protocolos e cifras | Saber se o servidor ainda aceita versões antigas ou cifras fracas. |
| Análise do certificado | Conferir validade, cadeia de confiança e nomes do certificado. |
| Falhas conhecidas | Verificar problemas como Heartbleed, ROBOT e renegociação insegura. |
| Comparação com referência | Ver o que falta para atender a uma configuração recomendada. |
| Outros serviços | Analisar também SMTP, LDAP, RDP, FTP e outros serviços com TLS. |
| Saída em JSON | Guardar e comparar resultados ao longo do tempo. |

**Escolha quando:** quiser conferir a configuração TLS de um ou mais servidores.

**Prefira outra quando:** quiser procurar outras falhas do servidor web: use o [Nikto](#34-nikto).

**Sintaxe e Comandos Principais:**

```bash
# Verificação com o conjunto padrão de testes
sslyze [servidor:porta]

# Apenas a análise do certificado
sslyze --certinfo [servidor:porta]

# Serviço de e-mail com STARTTLS
sslyze --starttls smtp [servidor:porta]

# Resultado salvo em JSON
sslyze --json_out=[resultado.json] [servidor:porta]
```

**Exemplo de uso:**

**Situação:** Conferir a configuração TLS de um servidor seu.

```bash
sslyze --json_out=resultado_tls.json site.example:443
```

**O que observar:** Os protocolos e cifras aceitos, os dados do certificado e, ao final, se o servidor atende à configuração de referência.
