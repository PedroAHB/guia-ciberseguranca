---
description: "Catálogo das principais ferramentas de cibersegurança para Kali Linux, em 11 categorias: o que cada uma faz, para que serve e como é o uso básico."
social:
  cards_layout_options:
    title: Guia de Cibersegurança com Kali Linux
---

# Guia de Cibersegurança com Kali Linux

<picture>
  <source type="image/avif" srcset="assets/img/capa-1024.avif 1024w, assets/img/capa-2048.avif 2048w" sizes="(max-width: 960px) 100vw, 920px">
  <img src="assets/img/capa.webp" width="2048" height="756" alt="Guia Cibersegurança — by Pedro Hackner" fetchpriority="high">
</picture>

Este guia reúne as principais ferramentas de cibersegurança para Kali Linux, divididas em 11 categorias. Para cada ferramenta, explica o que ela faz, para que serve e como é o uso básico. Assim, você descobre as opções de cada categoria e escolhe a mais adequada.

Cada categoria abre com uma tabela que compara as ferramentas. Em seguida, cada uma tem sua própria ficha, com descrição, principais funcionalidades, comandos básicos e um exemplo. Consulte as categorias em qualquer ordem, conforme o que você precisa encontrar.

Para ler sem internet ou imprimir, baixe o [guia em PDF](https://pedroahb.github.io/guia-ciberseguranca/guia-ciberseguranca.pdf).

!!! danger "Uso exclusivamente ético e autorizado"
    Execute as técnicas somente em laboratórios próprios ou ambientes cobertos por autorização formal e regras de engajamento. O operador é responsável por respeitar a legislação, o escopo acordado e a disponibilidade dos sistemas avaliados.

!!! info "Nota sobre versionamento"
    Ao lado do nome de cada ferramenta é indicada a versão estável mais recente do projeto na data indicada no fim de cada capítulo; a do Kali pode ser anterior. Essa referência serve como baseline para identificar eventuais mudanças de sintaxe, *flags* descontinuadas ou funcionalidades ausentes em instalações mais antigas. Como diversos projetos possuem ciclos de lançamento contínuos (*rolling release*), recomenda-se sempre confirmar a versão instalada localmente (geralmente via `--version`, `-v` ou `-h`) antes de aplicar os comandos deste documento.

## Categorias

Procura uma ferramenta específica? Veja o [Índice de ferramentas](indice-ferramentas.md), de A a Z. Não sabe o nome? Veja [Qual ferramenta usar?](qual-ferramenta.md), por necessidade. Em dúvida entre duas ou três? Use [Comparar ferramentas](comparar.md).

<div class="grid cards" markdown>

-   :material-account-search:{ .lg .middle } **[1. Reconhecimento Passivo e OSINT](01-reconhecimento-osint.md)**

    ---

    Para reunir informações públicas sobre domínios, e-mails e organizações a partir de fontes abertas.

    <!-- gerado: cartão 01 -->

    [theHarvester](01-reconhecimento-osint.md#11-theharvester) ·
    [Recon-ng](01-reconhecimento-osint.md#12-recon-ng) ·
    [Amass](01-reconhecimento-osint.md#13-owasp-amass) ·
    [Maltego](01-reconhecimento-osint.md#14-maltego)\* ·
    [SpiderFoot](01-reconhecimento-osint.md#15-spiderfoot) ·
    [DNSRecon](01-reconhecimento-osint.md#16-dnsrecon)

    <!-- /gerado -->

-   :material-lan:{ .lg .middle } **[2. Enumeração Ativa e Mapeamento de Rede](02-enumeracao-mapeamento-rede.md)**

    ---

    Para descobrir dispositivos, portas e serviços em uma rede.

    <!-- gerado: cartão 02 -->

    [Nmap](02-enumeracao-mapeamento-rede.md#21-nmap-network-mapper) ·
    [Masscan](02-enumeracao-mapeamento-rede.md#22-masscan) ·
    [Netdiscover](02-enumeracao-mapeamento-rede.md#23-netdiscover) ·
    [Legion](02-enumeracao-mapeamento-rede.md#24-legion)

    <!-- /gerado -->

-   :material-shield-search:{ .lg .middle } **[3. Análise de Vulnerabilidades](03-analise-vulnerabilidades.md)**

    ---

    Para encontrar falhas conhecidas e configurações inseguras em sistemas e servidores.

    <!-- gerado: cartão 03 -->

    [Nuclei](03-analise-vulnerabilidades.md#31-nuclei) ·
    [Nessus](03-analise-vulnerabilidades.md#32-nessus)\* ·
    [OpenVAS/GVM](03-analise-vulnerabilidades.md#33-openvas-greenbone-vulnerability-management)\* ·
    [Nikto](03-analise-vulnerabilidades.md#34-nikto) ·
    [SSLyze](03-analise-vulnerabilidades.md#35-sslyze)

    <!-- /gerado -->

-   :material-web:{ .lg .middle } **[4. Segurança de Aplicações Web e APIs](04-seguranca-web-apis.md)**

    ---

    Para analisar a segurança de sites, aplicações web e APIs.

    <!-- gerado: cartão 04 -->

    [Burp Suite](04-seguranca-web-apis.md#41-burp-suite) ·
    [ZAP](04-seguranca-web-apis.md#42-zap-zed-attack-proxy)\* ·
    [SQLmap](04-seguranca-web-apis.md#43-sqlmap) ·
    [ffuf](04-seguranca-web-apis.md#44-ffuf-fuzz-faster-u-fool) ·
    [WPScan](04-seguranca-web-apis.md#45-wpscan) ·
    [mitmproxy](04-seguranca-web-apis.md#46-mitmproxy)

    <!-- /gerado -->

-   :material-server-security:{ .lg .middle } **[5. Validação de Falhas e Senhas em Serviços de Rede](05-exploracao-servicos-bancos-dados.md)**

    ---

    Para validar falhas em serviços de rede, pesquisar *exploits* e testar credenciais.

    <!-- gerado: cartão 05 -->

    [Metasploit Framework](05-exploracao-servicos-bancos-dados.md#51-metasploit-framework) ·
    [SearchSploit](05-exploracao-servicos-bancos-dados.md#52-searchsploit) ·
    [Hydra](05-exploracao-servicos-bancos-dados.md#53-hydra) ·
    [NetExec](05-exploracao-servicos-bancos-dados.md#54-netexec-nxc) ·
    [Impacket](05-exploracao-servicos-bancos-dados.md#55-impacket)

    <!-- /gerado -->

-   :material-account-arrow-up:{ .lg .middle } **[6. Pós-Exploração e Escalonamento de Privilégios](06-pos-exploracao-escalonamento.md)**

    ---

    Para verificar permissões, credenciais e caminhos de privilégio em Linux, Windows e *Active Directory*.

    <!-- gerado: cartão 06 -->

    [PEASS-ng](06-pos-exploracao-escalonamento.md#61-peas-suite-linpeas-winpeas) ·
    [Mimikatz](06-pos-exploracao-escalonamento.md#62-mimikatz) ·
    [BloodHound](06-pos-exploracao-escalonamento.md#63-bloodhound)\*

    <!-- /gerado -->

-   :material-transit-connection-variant:{ .lg .middle } **[7. Movimentação Lateral e Persistência](07-movimentacao-lateral-persistencia.md)**

    ---

    Para criar túneis, usar *proxies* e acessar remotamente sistemas em redes internas.

    <!-- gerado: cartão 07 -->

    [Chisel](07-movimentacao-lateral-persistencia.md#71-chisel)\* ·
    [Proxychains-ng](07-movimentacao-lateral-persistencia.md#72-proxychains) ·
    [Evil-WinRM](07-movimentacao-lateral-persistencia.md#73-evil-winrm) ·
    [socat](07-movimentacao-lateral-persistencia.md#74-socat)

    <!-- /gerado -->

-   :material-key-variant:{ .lg .middle } **[8. Criptoanálise e Quebra de Senhas](08-criptoanalise-senhas.md)**

    ---

    Para avaliar a força de senhas a partir de *hashes* e gerar listas de palavras.

    <!-- gerado: cartão 08 -->

    [Hashcat](08-criptoanalise-senhas.md#81-hashcat) ·
    [John the Ripper](08-criptoanalise-senhas.md#82-john-the-ripper) ·
    [Crunch](08-criptoanalise-senhas.md#83-crunch) ·
    [CeWL](08-criptoanalise-senhas.md#84-cewl)

    <!-- /gerado -->

-   :material-wifi:{ .lg .middle } **[9. Auditoria de Redes Sem Fio (Wireless/RF)](09-auditoria-redes-wireless.md)**

    ---

    Para avaliar a segurança de redes Wi-Fi e identificar dispositivos sem fio.

    <!-- gerado: cartão 09 -->

    [Aircrack-ng](09-auditoria-redes-wireless.md#91-aircrack-ng) ·
    [Wifite](09-auditoria-redes-wireless.md#92-wifite) ·
    [Kismet](09-auditoria-redes-wireless.md#93-kismet)

    <!-- /gerado -->

-   :material-bug:{ .lg .middle } **[10. Engenharia Reversa e Análise de Malware](10-engenharia-reversa-malware.md)**

    ---

    Para entender o funcionamento de programas e arquivos suspeitos e analisar tráfego de rede.

    <!-- gerado: cartão 10 -->

    [Ghidra](10-engenharia-reversa-malware.md#101-ghidra)\* ·
    [Radare2](10-engenharia-reversa-malware.md#102-radare2) ·
    [Wireshark](10-engenharia-reversa-malware.md#103-wireshark) ·
    [Binwalk](10-engenharia-reversa-malware.md#104-binwalk) ·
    [Autopsy](10-engenharia-reversa-malware.md#105-autopsy) ·
    [Volatility 3](10-engenharia-reversa-malware.md#106-volatility-3)\*

    <!-- /gerado -->

-   :material-source-branch-check:{ .lg .middle } **[11. DevSecOps e Automação de Segurança](11-devsecops-automacao.md)**

    ---

    Para encontrar vulnerabilidades em código, contêineres e infraestrutura como código.

    <!-- gerado: cartão 11 -->

    [Trivy](11-devsecops-automacao.md#111-trivy)\* ·
    [Checkov](11-devsecops-automacao.md#112-checkov)\* ·
    [Semgrep](11-devsecops-automacao.md#113-semgrep)\* ·
    [Gitleaks](11-devsecops-automacao.md#114-gitleaks)\*

    <!-- /gerado -->

</div>

\* Não vem por padrão no Kali: veja [Instalação das ferramentas](#instalacao-das-ferramentas).

[Conclusão](conclusao.md)

## Como ler as fichas

Encontrou um termo que não conhece? Veja o [Glossário](glossario.md).

Cada ficha traz, abaixo do nome, da versão e das etiquetas:

- **Para que serve** e **Ficha rápida:** utilidade, interface, licença, sistemas e situação no Kali.
- **Como funciona:** descrição técnica, recolhida.
- **Principais Funcionalidades:** cada função e sua utilidade.
- **Escolha quando** e **Prefira outra quando:** como decidir entre as opções.
- **Atenção:** o principal cuidado, quando houver.
- **Sintaxe e Comandos Principais:** formato dos comandos.
- **Exemplo de uso:** um caso curto em laboratório.
- **Veja também:** outras opções e complementos.

Nos comandos, troque `<marcador>` pelo seu valor, sem os sinais `<` e `>`; o resto é digitado como aparece. O `sudo` indica que o comando precisa de privilégios de administrador.

## Instalação das ferramentas

Das 50 ferramentas do guia, 38 já vêm no conjunto padrão do Kali Linux ([`kali-linux-default`](https://www.kali.org/docs/general-use/metapackages/)), conferido em 30 de novembro de 2026. As outras 12 precisam ser instaladas à parte. Cada ficha traz o passo a passo, e a coluna "No Kali" das tabelas indica a situação de cada ferramenta.

<!-- gerado: instalação -->

| Instalação avulsa | Capítulo | Como é instalada |
| --- | --- | --- |
| [Maltego](01-reconhecimento-osint.md#14-maltego) | 1 | Repositório do Kali (`apt`) |
| [Nessus](03-analise-vulnerabilidades.md#32-nessus) | 3 | Pacote `.deb` do fabricante |
| [OpenVAS/GVM](03-analise-vulnerabilidades.md#33-openvas-greenbone-vulnerability-management) | 3 | Repositório do Kali (`apt`) |
| [ZAP](04-seguranca-web-apis.md#42-zap-zed-attack-proxy) | 4 | Repositório do Kali (`apt`) |
| [BloodHound](06-pos-exploracao-escalonamento.md#63-bloodhound) | 6 | Repositório do Kali (`apt`) |
| [Chisel](07-movimentacao-lateral-persistencia.md#71-chisel) | 7 | Repositório do Kali (`apt`) |
| [Ghidra](10-engenharia-reversa-malware.md#101-ghidra) | 10 | Repositório do Kali (`apt`) |
| [Volatility 3](10-engenharia-reversa-malware.md#106-volatility-3) | 10 | `pipx` |
| [Trivy](11-devsecops-automacao.md#111-trivy) | 11 | Repositório do Kali (`apt`) |
| [Checkov](11-devsecops-automacao.md#112-checkov) | 11 | `pipx` |
| [Semgrep](11-devsecops-automacao.md#113-semgrep) | 11 | `pipx` |
| [Gitleaks](11-devsecops-automacao.md#114-gitleaks) | 11 | Repositório do Kali (`apt`) |

<!-- /gerado -->

Se o seu Kali foi instalado sem o conjunto padrão (por exemplo, em uma imagem mínima, contêiner ou WSL), instale-o com:

```bash
sudo apt update
sudo apt install -y kali-linux-default
```
