---
description: "Termos técnicos usados no guia, explicados em poucas palavras: hash, proxy, porta, exploit, TLS e outros."
---

# Glossário

Os termos técnicos usados no guia, em ordem alfabética e em poucas palavras. A última coluna leva a uma ficha ou capítulo em que o termo aparece.

| Termo | O que é | Onde aparece |
| --- | --- | --- |
| Active Directory | Serviço da Microsoft que reúne usuários, computadores e permissões de uma rede Windows em um só lugar. | [BloodHound](06-pos-exploracao-escalonamento.md#63-bloodhound) |
| API | Forma padronizada de um programa pedir dados ou ações a outro. | [ZAP](04-seguranca-web-apis.md#42-zap-zed-attack-proxy) |
| ARP | Protocolo que descobre qual placa de rede usa cada endereço IP na rede local. | [Netdiscover](02-enumeracao-mapeamento-rede.md#23-netdiscover) |
| CI/CD | Integração e entrega contínuas: a cada mudança no código, os testes e a publicação rodam sozinhos. | [ZAP](04-seguranca-web-apis.md#42-zap-zed-attack-proxy) |
| Cifra | Método que embaralha os dados para que só quem tem a chave consiga lê-los. | [SSLyze](03-analise-vulnerabilidades.md#35-sslyze) |
| *Commit* | Registro de uma mudança no histórico de um projeto Git. | [Gitleaks](11-devsecops-automacao.md#114-gitleaks) |
| Contêiner | Pacote com uma aplicação e tudo de que ela precisa para rodar, separado do resto do sistema. | [Trivy](11-devsecops-automacao.md#111-trivy) |
| Cópia da memória | Arquivo com tudo o que estava na memória RAM de um computador em um momento. | [Volatility 3](10-engenharia-reversa-malware.md#106-volatility-3) |
| CVE | Código público que identifica uma falha conhecida, como CVE-2021-44228. | [SearchSploit](05-exploracao-servicos-bancos-dados.md#52-searchsploit) |
| Depurador | Programa que executa outro passo a passo, para ver o que ele faz em cada momento. | [Radare2](10-engenharia-reversa-malware.md#102-radare2) |
| Descompilador | Programa que transforma um executável em código legível, parecido com o que o originou. | [Ghidra](10-engenharia-reversa-malware.md#101-ghidra) |
| DNS | Sistema que traduz nomes, como exemplo.com, em endereços IP. | [DNSRecon](01-reconhecimento-osint.md#16-dnsrecon) |
| Engenharia reversa | Estudo de um programa pronto para entender como ele funciona, sem ter o código-fonte. | [Capítulo 10](10-engenharia-reversa-malware.md) |
| Entropia | Medida de quão aleatórios são os dados. Um valor alto sugere conteúdo compactado ou cifrado. | [Binwalk](10-engenharia-reversa-malware.md#104-binwalk) |
| Enumeração | Levantamento detalhado do que existe em um sistema ou rede, como serviços, usuários e pastas. | [Capítulo 2](02-enumeracao-mapeamento-rede.md) |
| Escalonamento de privilégios | Passagem de uma conta comum para outra com mais permissões, por falha ou configuração insegura. | [PEASS-ng](06-pos-exploracao-escalonamento.md#61-peas-suite-linpeas-winpeas) |
| Escopo | O que pode e o que não pode ser avaliado, conforme a autorização. | [Capítulo 2](02-enumeracao-mapeamento-rede.md) |
| *Exploit* | Código que demonstra ou aproveita uma falha específica. | [SearchSploit](05-exploracao-servicos-bancos-dados.md#52-searchsploit) |
| *Firewall* | Filtro que libera ou bloqueia conexões de acordo com regras. | [Netdiscover](02-enumeracao-mapeamento-rede.md#23-netdiscover) |
| *Firmware* | Programa gravado em um aparelho, como roteador ou câmera, que controla seu funcionamento. | [Binwalk](10-engenharia-reversa-malware.md#104-binwalk) |
| *Flag* | Opção acrescentada a um comando para mudar o que ele faz, como `-h` para pedir ajuda. | [Início](index.md) |
| Grafo | Desenho de itens ligados por linhas, que mostra como eles se relacionam. | [Maltego](01-reconhecimento-osint.md#14-maltego) |
| *Handshake* | Troca inicial de mensagens em que dois aparelhos combinam como será a conexão. | [Aircrack-ng](09-auditoria-redes-wireless.md#91-aircrack-ng) |
| *Hash* | Código de tamanho fixo calculado a partir de um dado e feito para não ser revertido. Sistemas guardam o *hash* no lugar da senha. | [Hashcat](08-criptoanalise-senhas.md#81-hashcat) |
| IDS e IPS | Sistemas que procuram sinais de ataque na rede. O IDS avisa; o IPS também bloqueia. | [Nmap](02-enumeracao-mapeamento-rede.md#21-nmap-network-mapper) |
| Infraestrutura como código (IaC) | Servidores, redes e permissões descritos em arquivos, em vez de configurados à mão. | [Checkov](11-devsecops-automacao.md#112-checkov) |
| Injeção de SQL (SQLi) | Falha em que um texto enviado pelo usuário é executado como comando no banco de dados. | [SQLmap](04-seguranca-web-apis.md#43-sqlmap) |
| Kerberos | Sistema de login de redes Windows que usa tíquetes temporários, em vez de enviar a senha a cada acesso. | [Impacket](05-exploracao-servicos-bancos-dados.md#55-impacket) |
| LDAP | Protocolo para consultar listas de usuários e computadores, como as do Active Directory. | [BloodHound](06-pos-exploracao-escalonamento.md#63-bloodhound) |
| Metadados | Informações sobre um arquivo, como autor, data e programa usado para criá-lo. | [CeWL](08-criptoanalise-senhas.md#84-cewl) |
| Modo monitor | Modo em que a placa Wi-Fi recebe todo o tráfego ao alcance, e não só o destinado a ela. | [Aircrack-ng](09-auditoria-redes-wireless.md#91-aircrack-ng) |
| NTLM | Método de login mais antigo das redes Windows, que usa o *hash* da senha. | [Impacket](05-exploracao-servicos-bancos-dados.md#55-impacket) |
| OSINT | Pesquisa em fontes públicas, como sites, registros de domínios e redes sociais. | [Capítulo 1](01-reconhecimento-osint.md) |
| *Payload* | Código que roda depois que uma falha é acionada. Em testes, serve para mostrar o impacto. | [Metasploit Framework](05-exploracao-servicos-bancos-dados.md#51-metasploit-framework) |
| Porta | Número que identifica um serviço em um computador. Sites com HTTPS, por exemplo, usam a 443. | [Nmap](02-enumeracao-mapeamento-rede.md#21-nmap-network-mapper) |
| Prova de conceito | Demonstração simples de que uma falha existe. | [SearchSploit](05-exploracao-servicos-bancos-dados.md#52-searchsploit) |
| *Proxy* | Intermediário que recebe as conexões e as repassa ao destino. Alguns permitem ver e alterar o tráfego. | [mitmproxy](04-seguranca-web-apis.md#46-mitmproxy) |
| SAST | Análise do código-fonte em busca de falhas, sem executar o programa. | [Semgrep](11-devsecops-automacao.md#113-semgrep) |
| SBOM | Lista de todos os componentes de um programa, com suas versões. | [Trivy](11-devsecops-automacao.md#111-trivy) |
| Segredo | Senha, chave ou *token* que não deveria ficar no código ou em arquivos compartilhados. | [Trivy](11-devsecops-automacao.md#111-trivy) |
| *Shell* | Programa que recebe e executa os comandos digitados no terminal. | [Evil-WinRM](07-movimentacao-lateral-persistencia.md#73-evil-winrm) |
| SMB | Protocolo que compartilha arquivos e impressoras em redes Windows. | [NetExec](05-exploracao-servicos-bancos-dados.md#54-netexec-nxc) |
| SSH | Protocolo de acesso remoto pelo terminal, com conexão cifrada. | [Hydra](05-exploracao-servicos-bancos-dados.md#53-hydra) |
| Subdomínio | Nome que fica dentro de um domínio, como loja.exemplo.com. | [Amass](01-reconhecimento-osint.md#13-owasp-amass) |
| TCP e UDP | Duas formas de enviar dados pela rede. O TCP confirma a entrega; o UDP envia sem confirmar. | [Nmap](02-enumeracao-mapeamento-rede.md#21-nmap-network-mapper) |
| TLS | Proteção que cifra a conexão. É o que torna um endereço HTTPS. | [SSLyze](03-analise-vulnerabilidades.md#35-sslyze) |
| *Token* | Código que identifica um usuário ou programa no lugar da senha. | [WPScan](04-seguranca-web-apis.md#45-wpscan) |
| Transferência de zona | Cópia de todos os registros DNS de um domínio. Aberta a qualquer pessoa, expõe a lista completa. | [DNSRecon](01-reconhecimento-osint.md#16-dnsrecon) |
| Túnel | Conexão que leva outra por dentro, como uma conexão TCP dentro de HTTP. | [Chisel](07-movimentacao-lateral-persistencia.md#71-chisel) |
| Varredura | Verificação automática de muitos endereços, portas ou páginas. | [Masscan](02-enumeracao-mapeamento-rede.md#22-masscan) |
| *Virtual host* | Site que divide o mesmo servidor com outros e é escolhido pelo nome. | [ffuf](04-seguranca-web-apis.md#44-ffuf-fuzz-faster-u-fool) |
| Vulnerabilidade | Falha que permite acesso indevido, perda de dados ou interrupção de um sistema. | [Nuclei](03-analise-vulnerabilidades.md#31-nuclei) |
| WEP, WPA e WPA2 | Gerações de proteção do Wi-Fi. O WEP é inseguro e não deve ser usado; o WPA2 ainda é comum, e o WPA3 é o mais novo. | [Aircrack-ng](09-auditoria-redes-wireless.md#91-aircrack-ng) |
| WinRM | Protocolo da Microsoft para administrar computadores Windows a distância. | [Evil-WinRM](07-movimentacao-lateral-persistencia.md#73-evil-winrm) |
| *Wordlist* | Lista de palavras usada para testar senhas, pastas ou nomes. | [Crunch](08-criptoanalise-senhas.md#83-crunch) |
| WPS | Recurso que conecta aparelhos ao Wi-Fi com um botão ou um PIN, sem digitar a senha. | [Wifite](09-auditoria-redes-wireless.md#92-wifite) |
| XSS | Falha que permite inserir um *script* em uma página vista por outras pessoas. | [Burp Suite](04-seguranca-web-apis.md#41-burp-suite) |
| YAML | Formato de texto para configurações, organizado por recuos. | [Nuclei](03-analise-vulnerabilidades.md#31-nuclei) |
