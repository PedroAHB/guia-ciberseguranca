---
description: "Ferramentas para encontrar vulnerabilidades e configurações inseguras em sistemas e servidores: para que servem e quando usar cada uma."
revisado: 2026-12-22
---

# 3. Análise de Vulnerabilidades

Reúne ferramentas que procuram vulnerabilidades conhecidas e configurações inseguras em sistemas, redes e servidores web. São usadas em auditorias, conformidade e rotinas de correção. Nessus e OpenVAS gerenciam varreduras completas, um comercial e outro aberto; Nuclei faz verificações rápidas com modelos; Nikto se concentra em servidores web; e SSLyze confere a configuração TLS.

<!-- gerado: tabela -->

| Ferramenta | Para que serve | Destaca-se em | Interface | Licença | No Kali |
| --- | --- | --- | --- | --- | --- |
| [Nuclei](#31-nuclei) | Procurar vulnerabilidades e configurações inseguras conhecidas com modelos prontos ou personalizados. | Verificações rápidas e fáceis de automatizar, escolhidas por tema e severidade | Terminal | Livre (MIT) | Já vem instalada |
| [Nessus](#32-nessus) | Analisar vulnerabilidades e conformidade em sistemas, com produto comercial e interface web. | Relatórios de conformidade (CIS, PCI DSS) e análise com acesso ao sistema | Web | Comercial (proprietária; edição Essentials gratuita) | [Instalação avulsa](#32-nessus) |
| [OpenVAS/GVM](#33-openvas-greenbone-vulnerability-management) | Gerenciar varreduras de vulnerabilidades com plataforma de código aberto e interface web. | Gestão completa de vulnerabilidades sem licença comercial | Web | Livre (GPL-2.0 no *scanner*; AGPL-3.0 no gvmd e no gsad) | [Instalação avulsa](#33-openvas-greenbone-vulnerability-management) |
| [Nikto](#34-nikto) | Verificar falhas de configuração e arquivos inseguros em servidores web. | Conferência rápida da configuração de um servidor web com um só comando | Terminal | Livre no código (GPL-3.0); base de dados com termos próprios | Já vem instalada |
| [SSLyze](#35-sslyze) | Verificar a configuração TLS de servidores, como certificado, protocolos e cifras. | Foco em TLS: certificado, protocolos, cifras e falhas conhecidas | Terminal | Livre (AGPL-3.0) | Já vem instalada |

<!-- /gerado -->

## 3.1 Nuclei <span class="tool-version">v3.11.1</span> { #31-nuclei data-toc-label="3.1 Nuclei" }

<span class="tool-tag">vulnerabilidades</span> <span class="tool-tag">web</span> <span class="tool-tag">terminal</span> <span class="tool-tag">automação</span>

**Para que serve:** Procurar vulnerabilidades e configurações inseguras conhecidas com modelos prontos ou personalizados.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Verificações rápidas e fáceis de automatizar, escolhidas por tema e severidade |
| Interface | Terminal |
| Licença | Livre (MIT) |
| Sistemas | Linux, Windows e macOS |
| No Kali | Já vem instalada (pacote `nuclei`) |
| Site oficial | [projectdiscovery.io/nuclei](https://projectdiscovery.io/nuclei) |
| Documentação | [docs.projectdiscovery.io](https://docs.projectdiscovery.io/opensource/nuclei/overview) |

??? info "Como funciona"

    O Nuclei, escrito em Go, lê modelos em YAML, muitos deles criados pela comunidade. Cada modelo diz qual requisição enviar, por HTTP, DNS, TCP ou SSL, e qual resposta indica o problema.

    Por isso, o resultado se baseia no comportamento observado, e não só na versão anunciada. A saída em JSON facilita o uso em integração contínua (CI/CD).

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
nuclei -u https://site.example

# Varredura a partir de um arquivo de IPs/Domínios exportando os resultados para JSON
nuclei -l <lista_de_alvos> -json-export <resultado.json>

# Varredura focada estritamente em vulnerabilidades críticas e altas (CVEs e exposições)
nuclei -u <alvo> -tags cve,exposure -severity critical,high
```

**Exemplo de uso:**

**Situação:** Verificar um ambiente de testes seu, com foco em configurações e CVEs.

```bash
nuclei -u https://staging.site.example -tags config,cve -severity critical,high,medium -o relatorio_nuclei.txt
```

**O que observar:** Cada linha traz o modelo acionado, a severidade e o endereço; confirme manualmente antes de tratar como falha.

**Veja também:** [OpenVAS/GVM](#33-openvas-greenbone-vulnerability-management) (alternativa: varreduras autenticadas em plataforma aberta) · [Nikto](#34-nikto) (alternativa: verificação rápida de servidores web) · [SSLyze](#35-sslyze) (complemento: detalha a configuração TLS)

## 3.2 Nessus <span class="tool-version">v10.12.7</span> { #32-nessus data-toc-label="3.2 Nessus" }

<span class="tool-tag">vulnerabilidades</span> <span class="tool-tag">rede</span> <span class="tool-tag">interface-gráfica</span>

**Para que serve:** Analisar vulnerabilidades e conformidade em sistemas, com produto comercial e interface web.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Relatórios de conformidade (CIS, PCI DSS) e análise com acesso ao sistema |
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

    O Nessus, da Tenable, é um produto comercial. Seu motor executa dezenas de milhares de *plugins*, escritos na linguagem NASL. O OpenVAS nasceu do código aberto original dele.

    Além de testar pela rede, ele pode entrar no sistema com credenciais e conferir a configuração por dentro. Os modelos de conformidade não estão disponíveis na edição Essentials.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Varreduras autenticadas | Avaliar por dentro a configuração de sistemas Windows e Linux. |
| Auditoria de conformidade | Comparar sistemas com referências como CIS, DISA STIG, HIPAA e PCI-DSS (só nas edições pagas). |
| Equipamentos de rede | Incluir *switches*, roteadores e *appliances* de segurança na análise. |
| Relatórios priorizados | Decidir o que corrigir primeiro, com base no risco (VPR). |

**Escolha quando:** precisar de conformidade e relatórios em um produto comercial.

**Prefira outra quando:** quiser uma plataforma de código aberto: use o [OpenVAS/GVM](#33-openvas-greenbone-vulnerability-management).

**Atenção:** Solução proprietária; varreduras autenticadas exigem credenciais dedicadas.

**Sintaxe e Comandos Principais:** Sendo uma plataforma *Enterprise* cuja operação interativa ocorre primariamente através de sua interface gráfica (GUI), a interação via terminal no Kali Linux restringe-se ao controle do *daemon* e manutenção do *backend*:

```bash
# Inicialização do daemon do Nessus (acesso padrão: https://127.0.0.1:8834)
sudo systemctl start nessusd

# Habilitação do serviço para inicialização contínua junto ao boot do SO
sudo systemctl enable nessusd

# Atualização manual dos plugins pela internet
sudo /opt/nessus/sbin/nessuscli update --plugins-only

# Atualização sem internet, com o arquivo baixado da Tenable
sudo /opt/nessus/sbin/nessuscli update <plugins.tar.gz>
```

**Exemplo de uso:**

**Situação:** Iniciar o serviço para avaliar máquinas do seu laboratório.

```bash
sudo systemctl start nessusd
```

**O que observar:** Em `https://localhost:8834`, crie uma varredura a partir de um modelo e veja os resultados agrupados por severidade e por máquina.

**Veja também:** [Nuclei](#31-nuclei) (alternativa: verificações rápidas com modelos) · [Nmap](02-enumeracao-mapeamento-rede.md#21-nmap-network-mapper) (complemento: mostra portas e serviços da rede)

## 3.3 OpenVAS (Greenbone Vulnerability Management) <span class="tool-version">GVM v26.48</span> { #33-openvas-greenbone-vulnerability-management data-toc-label="3.3 OpenVAS/GVM" }

<span class="tool-tag">vulnerabilidades</span> <span class="tool-tag">rede</span> <span class="tool-tag">interface-gráfica</span>

**Para que serve:** Gerenciar varreduras de vulnerabilidades com plataforma de código aberto e interface web.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Gestão completa de vulnerabilidades sem licença comercial |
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

    O OpenVAS é formado por vários serviços: um gerencia as varreduras (gvmd), outro oferece a interface web (gsad) e outro executa os testes (ospd-openvas). Os testes, chamados NVTs, são escritos na linguagem NASL.

    Com credenciais, ele entra no sistema por SSH, SMB ou WMI e confere permissões, registro e atualizações instaladas. Assim, não depende só da versão que o serviço anuncia.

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

**Veja também:** [Nessus](#32-nessus) (alternativa: produto comercial com relatórios de conformidade) · [Metasploit Framework](05-exploracao-servicos-bancos-dados.md#51-metasploit-framework) (complemento: valida vulnerabilidades conhecidas) · [SearchSploit](05-exploracao-servicos-bancos-dados.md#52-searchsploit) (complemento: pesquisa *exploits* públicos por versão)

## 3.4 Nikto <span class="tool-version">v2.6.1</span> { #34-nikto data-toc-label="3.4 Nikto" }

<span class="tool-tag">web</span> <span class="tool-tag">vulnerabilidades</span> <span class="tool-tag">terminal</span>

**Para que serve:** Verificar falhas de configuração e arquivos inseguros em servidores web.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Conferência rápida da configuração de um servidor web com um só comando |
| Interface | Terminal |
| Licença | Livre no código (GPL-3.0); base de dados com termos próprios |
| Sistemas | Linux, outros Unix e Windows |
| No Kali | Já vem instalada (pacote `nikto`) |
| Site oficial | [github.com/sullo/nikto](https://github.com/sullo/nikto) |
| Documentação | [Wiki do projeto](https://github.com/sullo/nikto/wiki) |

??? info "Como funciona"

    O Nikto, escrito em Perl, envia milhares de requisições prontas e compara as respostas com um banco de mais de 7.000 testes: arquivos perigosos, diretórios padrão, *scripts* CGI vulneráveis e cabeçalhos de segurança ausentes.

    Ele avalia a configuração do servidor, e não a lógica da aplicação; por isso, não procura a fundo falhas como injeção de SQL ou XSS. O volume de requisições chama a atenção no servidor avaliado.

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
nikto -h http://site.example

# Varredura forçando a comunicação via SSL/TLS (porta 443)
nikto -h https://site.example -ssl

# Varredura direcionada a arquivos interessantes, configurações padrão e divulgação de informações
# (Tuning: 1 = arquivos interessantes, 2 = configuração/arquivo padrão, 3 = divulgação de informações)
nikto -h http://site.example -Tuning 1,2,3

# Varredura abrangente com exportação estruturada do relatório em formato HTML
nikto -h http://site.example -Format htm -o <relatorio.html>
```

**Exemplo de uso:**

**Situação:** Conferir a configuração de um servidor web do seu laboratório.

```bash
nikto -h http://192.168.56.40 -Tuning 1,2,3 -Format txt -o relatorio_nikto.txt
```

**O que observar:** Cabeçalhos ausentes, arquivos expostos e versões antigas; cada item precisa ser confirmado.

**Veja também:** [WPScan](04-seguranca-web-apis.md#45-wpscan) (alternativa: análise dedicada a WordPress) · [ZAP](04-seguranca-web-apis.md#42-zap-zed-attack-proxy) (alternativa: percorre e analisa a aplicação web) · [SSLyze](#35-sslyze) (complemento: confere a configuração TLS do servidor)

## 3.5 SSLyze <span class="tool-version">v7.0.1</span> { #35-sslyze data-toc-label="3.5 SSLyze" }

<span class="tool-tag">rede</span> <span class="tool-tag">vulnerabilidades</span> <span class="tool-tag">terminal</span> <span class="tool-tag">automação</span>

**Para que serve:** Verificar a configuração TLS de servidores, como certificado, protocolos e cifras.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Foco em TLS: certificado, protocolos, cifras e falhas conhecidas |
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
sslyze <servidor>:<porta>

# Apenas a análise do certificado
sslyze --certinfo <servidor>:<porta>

# Serviço de e-mail com STARTTLS
sslyze --starttls smtp <servidor>:<porta>

# Resultado salvo em JSON
sslyze --json_out=<resultado.json> <servidor>:<porta>
```

**Exemplo de uso:**

**Situação:** Conferir a configuração TLS de um servidor seu.

```bash
sslyze --json_out=resultado_tls.json site.example:443
```

**O que observar:** Os protocolos e cifras aceitos, os dados do certificado e, ao final, se o servidor atende à configuração de referência.

**Veja também:** [Nuclei](#31-nuclei) (complemento: verifica outras configurações inseguras conhecidas) · [Wireshark](10-engenharia-reversa-malware.md#103-wireshark) (complemento: inspeciona o tráfego TLS)
