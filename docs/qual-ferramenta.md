---
description: "Escolha a ferramenta pelo que você precisa fazer: cada linha mostra as opções do guia e quando preferir cada uma."
---

# Qual Ferramenta Usar?

Parta do que você precisa fazer. Cada linha vale sozinha e mostra de uma a três ferramentas do guia e quando preferir cada uma. Se já sabe o nome, use o [Índice de ferramentas](indice-ferramentas.md). Ficou em dúvida entre duas ou três? Use [Comparar ferramentas](comparar.md).

\* Não vem por padrão no Kali: veja [Instalação das ferramentas](index.md#instalacao-das-ferramentas).

## Pesquisar informações públicas

| Quero… | Ferramentas | Escolha quando… |
| --- | --- | --- |
| Encontrar e-mails e subdomínios de um domínio | [theHarvester](01-reconhecimento-osint.md#11-theharvester) · [Amass](01-reconhecimento-osint.md#13-owasp-amass) | theHarvester para uma coleta inicial de e-mails, subdomínios e IPs; Amass para um inventário profundo de subdomínios. |
| Conferir os registros DNS de um domínio | [DNSRecon](01-reconhecimento-osint.md#16-dnsrecon) | Quiser ver servidores de nomes, endereços e transferência de zona. |
| Automatizar pesquisas em muitas fontes | [SpiderFoot](01-reconhecimento-osint.md#15-spiderfoot) · [Recon-ng](01-reconhecimento-osint.md#12-recon-ng) | SpiderFoot para varreduras automáticas com interface web; Recon-ng para escolher módulos e guardar tudo em um banco de dados. |
| Ver em um grafo como domínios, pessoas e redes se relacionam | [Maltego](01-reconhecimento-osint.md#14-maltego)\* | Quiser explorar as relações de forma visual e interativa. |

## Conhecer a rede

| Quero… | Ferramentas | Escolha quando… |
| --- | --- | --- |
| Saber quais dispositivos e serviços existem em uma rede | [Nmap](02-enumeracao-mapeamento-rede.md#21-nmap-network-mapper) · [Netdiscover](02-enumeracao-mapeamento-rede.md#23-netdiscover) | Nmap para portas, versões e sistemas operacionais; Netdiscover para listar só os dispositivos da rede local, por ARP. |
| Verificar portas em faixas muito grandes | [Masscan](02-enumeracao-mapeamento-rede.md#22-masscan) · [Nmap](02-enumeracao-mapeamento-rede.md#21-nmap-network-mapper) | Masscan quando a velocidade importa mais; Nmap quando precisar de detalhes de cada serviço. |
| Reunir a varredura e os resultados em uma interface gráfica | [Legion](02-enumeracao-mapeamento-rede.md#24-legion) | Preferir uma interface gráfica que aciona várias ferramentas. |

## Encontrar falhas

| Quero… | Ferramentas | Escolha quando… |
| --- | --- | --- |
| Procurar vulnerabilidades em servidores e redes | [Nessus](03-analise-vulnerabilidades.md#32-nessus)\* · [OpenVAS/GVM](03-analise-vulnerabilidades.md#33-openvas-greenbone-vulnerability-management)\* · [Nuclei](03-analise-vulnerabilidades.md#31-nuclei) | Nessus se aceitar um produto comercial; OpenVAS para uma plataforma aberta; Nuclei para verificações rápidas com modelos YAML. |
| Verificar configurações inseguras de um servidor web | [Nikto](03-analise-vulnerabilidades.md#34-nikto) · [Nuclei](03-analise-vulnerabilidades.md#31-nuclei) | Nikto para cabeçalhos, diretórios e arquivos expostos; Nuclei para filtrar verificações por tema e severidade. |
| Conferir a configuração TLS de um servidor | [SSLyze](03-analise-vulnerabilidades.md#35-sslyze) | Quiser ver certificado, protocolos, cifras e falhas conhecidas de TLS. |
| Saber se existe *exploit* público para uma versão | [SearchSploit](05-exploracao-servicos-bancos-dados.md#52-searchsploit) | Quiser consultar o Exploit-DB sem usar a internet. |
| Validar uma vulnerabilidade conhecida em laboratório | [Metasploit Framework](05-exploracao-servicos-bancos-dados.md#51-metasploit-framework) | Precisar de uma grande biblioteca de módulos para várias plataformas. |

## Analisar aplicações web

| Quero… | Ferramentas | Escolha quando… |
| --- | --- | --- |
| Ver e modificar requisições de uma aplicação | [Burp Suite](04-seguranca-web-apis.md#41-burp-suite) · [ZAP](04-seguranca-web-apis.md#42-zap-zed-attack-proxy)\* · [mitmproxy](04-seguranca-web-apis.md#46-mitmproxy) | Burp Suite para testes manuais com extensões; ZAP para uma opção de código aberto; mitmproxy para automatizar com *scripts* em Python. |
| Automatizar a análise de uma aplicação em CI/CD | [ZAP](04-seguranca-web-apis.md#42-zap-zed-attack-proxy)\* · [Nuclei](03-analise-vulnerabilidades.md#31-nuclei) | ZAP para percorrer e analisar a aplicação; Nuclei para verificações conhecidas com modelos. |
| Descobrir páginas, arquivos e parâmetros | [ffuf](04-seguranca-web-apis.md#44-ffuf-fuzz-faster-u-fool) | Quiser testar listas de nomes e filtrar as respostas. |
| Conferir se um parâmetro permite injeção de SQL | [SQLmap](04-seguranca-web-apis.md#43-sqlmap) | O foco for só injeção de SQL, em vários bancos de dados. |
| Verificar um site WordPress | [WPScan](04-seguranca-web-apis.md#45-wpscan) | O site usar WordPress, com seus temas e extensões. |

## Avaliar senhas

| Quero… | Ferramentas | Escolha quando… |
| --- | --- | --- |
| Avaliar a força de senhas a partir de *hashes* | [Hashcat](08-criptoanalise-senhas.md#81-hashcat) · [John the Ripper](08-criptoanalise-senhas.md#82-john-the-ripper) | Hashcat para grandes volumes com GPU; John the Ripper para identificar formatos e ler arquivos protegidos. |
| Encontrar senhas fracas em serviços de rede | [Hydra](05-exploracao-servicos-bancos-dados.md#53-hydra) · [NetExec](05-exploracao-servicos-bancos-dados.md#54-netexec-nxc) | Hydra para muitos protocolos, como SSH e FTP; NetExec para redes Windows e *Active Directory*. |
| Gerar listas de palavras | [Crunch](08-criptoanalise-senhas.md#83-crunch) · [CeWL](08-criptoanalise-senhas.md#84-cewl) | Crunch quando souber o tamanho ou o padrão; CeWL para usar o vocabulário de um site. |

## Avaliar Wi-Fi

| Quero… | Ferramentas | Escolha quando… |
| --- | --- | --- |
| Avaliar a segurança de uma rede Wi-Fi | [Aircrack-ng](09-auditoria-redes-wireless.md#91-aircrack-ng) · [Wifite](09-auditoria-redes-wireless.md#92-wifite) | Aircrack-ng para controlar cada ferramenta da suíte; Wifite para automatizar o trabalho. |
| Identificar redes e dispositivos sem fio ao redor | [Kismet](09-auditoria-redes-wireless.md#93-kismet) | Quiser monitorar de forma passiva Wi-Fi, Bluetooth e Zigbee. |

## Analisar arquivos e tráfego

| Quero… | Ferramentas | Escolha quando… |
| --- | --- | --- |
| Entender o que um programa faz | [Ghidra](10-engenharia-reversa-malware.md#101-ghidra)\* · [Radare2](10-engenharia-reversa-malware.md#102-radare2) | Ghidra para descompilar em interface gráfica; Radare2 para trabalhar e depurar na linha de comando. |
| Ver o que há dentro de um *firmware* | [Binwalk](10-engenharia-reversa-malware.md#104-binwalk) | Quiser identificar e extrair arquivos contidos em outro arquivo. |
| Ver o que estava em execução em uma cópia da memória | [Volatility 3](10-engenharia-reversa-malware.md#106-volatility-3)\* | Precisar ver processos, conexões e comandos que estavam em uso. |
| Examinar uma imagem de disco | [Autopsy](10-engenharia-reversa-malware.md#105-autopsy) | Precisar ver arquivos, itens apagados e linha do tempo. |
| Ver o tráfego que passa na rede | [Wireshark](10-engenharia-reversa-malware.md#103-wireshark) | Quiser capturar, filtrar e remontar conversas entre sistemas. |

## Proteger código e contêineres

| Quero… | Ferramentas | Escolha quando… |
| --- | --- | --- |
| Procurar vulnerabilidades em uma imagem de contêiner | [Trivy](11-devsecops-automacao.md#111-trivy)\* | Quiser analisar o sistema da imagem e as dependências, ou gerar um SBOM. |
| Revisar Terraform, Kubernetes e outras definições de infraestrutura | [Checkov](11-devsecops-automacao.md#112-checkov)\* · [Trivy](11-devsecops-automacao.md#111-trivy)\* | Checkov para políticas personalizadas e referências como o CIS; Trivy para reunir essa e outras análises em uma ferramenta. |
| Encontrar segredos expostos | [Gitleaks](11-devsecops-automacao.md#114-gitleaks)\* · [Trivy](11-devsecops-automacao.md#111-trivy)\* · [Checkov](11-devsecops-automacao.md#112-checkov)\* | Gitleaks para o histórico do Git; Trivy para código e imagens; Checkov para arquivos de infraestrutura. |
| Encontrar falhas no código-fonte | [Semgrep](11-devsecops-automacao.md#113-semgrep)\* | Quiser regras prontas ou próprias para várias linguagens. |

## Windows e Active Directory

| Quero… | Ferramentas | Escolha quando… |
| --- | --- | --- |
| Ver permissões e relações de risco no *Active Directory* | [BloodHound](06-pos-exploracao-escalonamento.md#63-bloodhound)\* | Quiser enxergar as relações do domínio em um grafo. |
| Conferir credenciais e permissões em muitas máquinas | [NetExec](05-exploracao-servicos-bancos-dados.md#54-netexec-nxc) | Precisar verificar várias máquinas por SMB, WinRM, LDAP, MSSQL ou SSH. |
| Consultar protocolos de redes Windows com *scripts* | [Impacket](05-exploracao-servicos-bancos-dados.md#55-impacket) | Precisar de um cliente SMB, LDAP ou MSSQL no terminal ou de uma biblioteca em Python. |
| Listar configurações inseguras de uma máquina | [PEASS-ng](06-pos-exploracao-escalonamento.md#61-peas-suite-linpeas-winpeas) | Quiser um relatório priorizado, no Windows (WinPEAS) ou no Linux (LinPEAS). |
| Demonstrar o risco de credenciais na memória | [Mimikatz](06-pos-exploracao-escalonamento.md#62-mimikatz) | O objetivo for mostrar o que fica exposto no processo LSASS. |
| Acessar uma máquina Windows pelo terminal | [Evil-WinRM](07-movimentacao-lateral-persistencia.md#73-evil-winrm) | O WinRM estiver habilitado e você tiver credenciais válidas. |

## Usar túneis e *proxies*

| Quero… | Ferramentas | Escolha quando… |
| --- | --- | --- |
| Criar um túnel entre duas máquinas | [Chisel](07-movimentacao-lateral-persistencia.md#71-chisel)\* | Precisar transportar TCP ou UDP sobre HTTP. |
| Redirecionar uma porta para outra máquina | [socat](07-movimentacao-lateral-persistencia.md#74-socat) | Quiser ligar dois pontos, como porta, arquivo, programa ou TLS. |
| Fazer um programa usar um *proxy* | [Proxychains-ng](07-movimentacao-lateral-persistencia.md#72-proxychains) | O programa não tiver suporte próprio a *proxy*. |
