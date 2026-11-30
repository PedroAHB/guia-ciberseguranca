---
description: "Ferramentas para identificar, validar e priorizar vulnerabilidades em infraestruturas e aplicações."
---

# 3. Análise de Vulnerabilidades

Nesta fase do ciclo de auditoria, o foco transita do [mapeamento topológico realizado na fase anterior](02-enumeracao-mapeamento-rede.md) para a identificação ativa e triagem de falhas de segurança. O objetivo é correlacionar os serviços e versões descobertos com bancos de dados de vulnerabilidades conhecidas (CVEs), além de auditar configurações sistêmicas (*misconfigurations*) e credenciais padrão.

| Ferramenta | Camada/escopo principal | Melhor aplicação | Principal cuidado | No Kali |
| --- | --- | --- | --- | --- |
| Nuclei | Camada 7 e protocolos de rede, via *templates* YAML | Verificações rápidas e automatizadas em esteiras CI/CD | *Templates* enviam requisições reais; filtre por *tags* e severidade | Já vem instalada |
| Nessus | Rede e auditoria autenticada do sistema | Conformidade (CIS, PCI-DSS) e varreduras com credenciais | Solução proprietária; varreduras autenticadas exigem credenciais dedicadas | [Instalação avulsa](#32-nessus) |
| OpenVAS/GVM | Arquitetura de serviços com feed comunitário | Gestão de vulnerabilidades *open source* com varreduras autenticadas | Exige sincronizar os feeds e validar a instalação antes do uso | [Instalação avulsa](#33-openvas-greenbone-vulnerability-management) |
| Nikto | Servidores HTTP/HTTPS | Encontrar falhas de configuração triviais em servidores web | Ferramenta ruidosa, com grande volume de requisições | Já vem instalada |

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

**Exemplo Prático de Aplicação:**

- **Cenário:** No contexto de uma esteira DevSecOps, um novo *deploy* de uma aplicação web (*release candidate*) acaba de ser provisionado no ambiente de *staging* ([https://staging.alvo.com](https://staging.alvo.com)). Antes de promover o código para produção, o analista automatiza o Nuclei no *pipeline* para garantir que não haja arquivos de ambiente expostos (como .env ou .git) e que a aplicação não esteja vulnerável a falhas críticas recém-descobertas.
- **Comando Executado:**

```bash
nuclei -u https://staging.alvo.com -tags config,cve -severity critical,high,medium -o relatorio_nuclei_staging.txt
```

- **Resultado Esperado:** O Nuclei compilará os *templates* que correspondam às *tags* e severidades solicitadas e disparará requisições simultâneas contra o ambiente de *staging*. Caso encontre, por exemplo, um diretório .git exposto ou um painel de administração vulnerável a uma CVE específica, a correspondência será validada (evitando falsos positivos) e registrada no arquivo relatorio_nuclei_staging.txt, podendo acionar o bloqueio automático do *deploy* na esteira de CI/CD.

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

**Sintaxe e Comandos Principais:** Sendo uma plataforma *Enterprise* cuja operação interativa ocorre primariamente através de sua interface gráfica (GUI), a interação via terminal no Kali Linux restringe-se ao controle do *daemon* e manutenção do *backend*:

```bash
# Inicialização do daemon do Nessus (acesso padrão: https://127.0.0.1:8834)
sudo systemctl start nessusd

# Habilitação do serviço para inicialização contínua junto ao boot do SO
sudo systemctl enable nessusd

# Atualização manual do banco de dados de plugins (útil para redes air-gapped)
sudo /opt/nessus/sbin/nessuscli update
```

**Exemplo Prático de Aplicação:**

- **Cenário:** Uma instituição financeira necessita validar se a sua infraestrutura interna (10.50.0.0/24) está em estrita conformidade com as diretrizes do PCI-DSS antes de uma auditoria oficial externa. É imperativo atestar a ausência de protocolos legados (como SMBv1 ou Telnet), validar políticas de expiração de senhas e garantir o *patching* de 100% dos *hosts*. O uso de *exploits* é terminantemente proibido para evitar *downtime*.
- **Execução Prática:** O analista acessa a interface web no localhost, cria uma varredura utilizando o *template* "PCI-DSS Network Scan", insere as credenciais de um usuário com privilégios de leitura no domínio do *Active Directory* e define a sub-rede alvo.
- **Resultado Esperado:** O Nessus autenticará silenciosamente via SMB/WMI em cada servidor, lerá as chaves de registro e as políticas de grupo local. Ao concluir, entregará um relatório de auditoria segmentando falhas de *software* (CVEs pendentes) de violações de política (ex: ausência de bloqueio de conta após 5 tentativas falhas), exigidas pelo padrão PCI.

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

**Sintaxe e Comandos Principais:** A interação em terminal no Kali Linux é primariamente focada na gestão da infraestrutura da ferramenta, sendo a execução de varreduras conduzida pela interface web:

```bash
# 1. Sincronização mandatória dos feeds de inteligência (executada periodicamente)
sudo greenbone-feed-sync

# 2. Inicialização dos daemons e do servidor web (acesso padrão: https://127.0.0.1:9392)
sudo gvm-start

# 3. Execução de rotina de diagnóstico para validação da integridade da instalação
sudo gvm-check-setup
```

**Exemplo Prático de Aplicação:**

- **Cenário:** Em um engajamento *White Box*, o analista necessita validar se um bloco de servidores Linux da DMZ (192.168.50.0/24) está vulnerável a falhas de escalonamento de privilégio local ou se possui bibliotecas do sistema desatualizadas (ex: OpenSSL vulnerável). O escopo exige evidências concretas, não apenas inferências baseadas em portas abertas.
- **Execução Prática:** O analista garante que os serviços estão ativos executando sudo gvm-start. No navegador corporativo, acessa [https://127.0.0.1:9392](https://127.0.0.1:9392). Navega até a seção de configurações e adiciona chaves SSH privadas no gerenciador de credenciais (*Credentials*). Em seguida, cria um escopo (*Target*) apontando para 192.168.50.0/24, associa a credencial SSH previamente cadastrada e inicia uma tarefa (*Task*) de varredura com o perfil "Full and fast".
- **Resultado Esperado:** O motor OSPd efetuará login SSH legítimo em cada máquina, rodará comandos locais (como consultas ao gerenciador de pacotes dpkg ou rpm) e validará o estado real do sistema. A interface web processará esses dados e disponibilizará um relatório em PDF ou XML pontuando os CVEs confirmados e os respectivos *links* de mitigação do fornecedor.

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

**Exemplo Prático de Aplicação:**

- **Cenário:** Em um engajamento de *Penetration Testing*, a equipe de infraestrutura do cliente subiu às pressas um servidor web Apache legado (10.0.30.15) para hospedar uma intranet temporária. Antes de tentar explorar os formulários de login da aplicação, o analista decide validar se os administradores deixaram arquivos de configuração críticos, *scripts* de teste do Apache ou páginas de documentação acessíveis na raiz do servidor.
- **Comando Executado:**

```bash
nikto -h http://10.0.30.15 -Tuning 1,2,3 -Format txt -o relatorio_nikto_intranet.txt
```

- **Resultado Esperado:** O Nikto disparará suas baterias de teste sem evasão. O *output* indicará que o cabeçalho X-Content-Type-Options não está definido e revelará a existência de um arquivo /phpinfo.php esquecido na raiz do servidor (expondo variáveis de ambiente e o *path* absoluto do sistema de arquivos). Todas as ocorrências serão salvas e indexadas no arquivo relatorio_nikto_intranet.txt para inclusão como apontamento de baixa/média severidade no relatório executivo.
