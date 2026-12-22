---
description: "Ferramentas de túneis, proxies e acesso remoto a redes internas: para que servem e quando usar cada uma."
revisado: 2026-12-22
---

# 7. Movimentação Lateral e Persistência

Reúne ferramentas que criam túneis, usam *proxies* e dão acesso remoto a sistemas em redes internas. São usadas em administração, auditorias e laboratórios. Chisel cria o túnel, Proxychains faz outros programas usarem um *proxy*, Evil-WinRM abre um terminal em máquinas Windows e socat liga e redireciona conexões.

<!-- gerado: tabela -->

| Ferramenta | Para que serve | Destaca-se em | Interface | Licença | No Kali |
| --- | --- | --- | --- | --- | --- |
| [Chisel](#71-chisel) | Criar túneis TCP e UDP sobre HTTP entre duas máquinas. | Alcançar segmentos internos a partir de um host pivô; escopo: tunelamento TCP/UDP sobre HTTP/WebSocket | Terminal | Livre (MIT) | [Instalação avulsa](#71-chisel) |
| [Proxychains-ng](#72-proxychains) | Fazer programas sem suporte a *proxy* usarem um ou mais *proxies*. | Rotear ferramentas sem suporte nativo a *proxy*; escopo: redirecionamento de conexões por cadeia de *proxies* | Terminal | Livre (GPL-2.0) | Já vem instalada |
| [Evil-WinRM](#73-evil-winrm) | Acessar e administrar remotamente máquinas Windows pelo protocolo WinRM. | Acesso interativo a hosts Windows; escopo: *Shell* remota via WinRM (portas 5985/5986) | Terminal | Livre (LGPL-3.0) | Já vem instalada |
| [socat](#74-socat) | Ligar dois pontos de comunicação, como portas, arquivos, programas e conexões TLS. | Redirecionar e converter conexões; escopo: TCP, UDP, TLS, soquetes Unix, arquivos e programas | Terminal | Livre (GPL-2.0) | Já vem instalada |

<!-- /gerado -->

## 7.1 Chisel <span class="tool-version">v1.13.1</span> { #71-chisel data-toc-label="7.1 Chisel" }

<span class="tool-tag">rede</span> <span class="tool-tag">terminal</span>

**Para que serve:** Criar túneis TCP e UDP sobre HTTP entre duas máquinas.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Alcançar segmentos internos a partir de um host pivô; escopo: tunelamento TCP/UDP sobre HTTP/WebSocket |
| Interface | Terminal |
| Licença | Livre (MIT) |
| Sistemas | Linux, Windows, macOS e OpenBSD |
| No Kali | Instalação avulsa (pacote `chisel`) |
| Site oficial | [github.com/jpillora/chisel](https://github.com/jpillora/chisel) |
| Documentação | [README do projeto](https://github.com/jpillora/chisel#readme) |

!!! info "Instalação avulsa: não vem por padrão no Kali"

    1. Atualize a lista de pacotes e instale:

        ```bash
        sudo apt update
        sudo apt install -y chisel
        ```

    2. Confira a instalação:

        ```bash
        chisel --version
        ```

    O pacote `chisel-common-binaries` reúne binários prontos para outros sistemas.

    Fonte: [kali.org/tools/chisel](https://www.kali.org/tools/chisel/).

??? info "Como funciona"

    O Chisel é uma ferramenta de tunelamento TCP/UDP desenvolvida em Go e compilada como um binário estático único (sem dependências externas), projetada para estabelecer túneis criptografados sobre HTTP/WebSocket entre um cliente e um servidor.

    Em baixo nível, a ferramenta opera em uma arquitetura cliente-servidor: uma instância atua como servidor (tipicamente na máquina do atacante, expondo uma porta de escuta), enquanto a outra atua como cliente (executada no *host* pivô comprometido), estabelecendo uma conexão *outbound* multiplexada sobre uma única sessão SSH encapsulada dentro de WebSocket.

    Como o transporte é HTTP, o túnel funciona em redes que só liberam a saída web, e vários túneis lógicos (*forward* e *reverse*) compartilham a mesma conexão.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Túnel reverso | Alcançar serviços de uma rede interna com conexão iniciada por dentro dela. |
| Túnel direto | Levar uma porta local até um serviço remoto. |
| Vários túneis em uma conexão | Manter vários redirecionamentos com uma única conexão TCP. |
| Transporte sobre HTTP | Funcionar em redes em que só há tráfego web. |
| *Proxy* SOCKS5 | Encaminhar outras ferramentas pelo túnel. |

**Escolha quando:** precisar criar um túnel entre duas máquinas.

**Prefira outra quando:** já tiver um *proxy* e só precisar que um programa o use: use o [Proxychains-ng](#72-proxychains).

**Atenção:** Contorna *firewalls* de saída; mantenha apenas durante o teste autorizado.

**Sintaxe e Comandos Principais:**

```bash
# Inicialização do servidor Chisel na máquina atacante (com suporte a criação de proxy SOCKS5 pelo cliente)
chisel server -p <porta> --reverse

# Conexão do cliente (executado no host pivô comprometido) estabelecendo um proxy SOCKS5 reverso
chisel client <servidor>:<porta> R:socks

# Tunelamento direto (forward) de uma porta interna específica de um segundo host para a máquina atacante
chisel client <servidor>:<porta> <porta_local>:<host_interno>:<porta_remota>
```

**Exemplo de uso:**

**Situação:** Criar, entre duas máquinas do seu laboratório, um *proxy* SOCKS5 para alcançar uma rede interna de testes.

```bash
# Na máquina que oferece o proxy
chisel server -p 8000 --reverse

# Na máquina que está na rede interna
chisel client 203.0.113.50:8000 R:socks
```

**O que observar:** O servidor registra a sessão aberta e passa a oferecer um *proxy* SOCKS5 local em `127.0.0.1:1080`.

**Veja também:** [socat](#74-socat) (alternativa: redireciona portas sem cliente próprio) · [Evil-WinRM](#73-evil-winrm) (complemento: acesso remoto a máquinas Windows) · [Wireshark](10-engenharia-reversa-malware.md#103-wireshark) (complemento: mostra o tráfego do túnel)

## 7.2 Proxychains-ng <span class="tool-version">v4.18</span> { #72-proxychains data-toc-label="7.2 Proxychains-ng" }

<span class="tool-tag">rede</span> <span class="tool-tag">terminal</span>

**Para que serve:** Fazer programas sem suporte a *proxy* usarem um ou mais *proxies*.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Rotear ferramentas sem suporte nativo a *proxy*; escopo: redirecionamento de conexões por cadeia de *proxies* |
| Interface | Terminal |
| Licença | Livre (GPL-2.0) |
| Sistemas | Linux, BSD, macOS e Haiku |
| No Kali | Já vem instalada (pacote `proxychains4`) |
| Site oficial | [github.com/rofl0r/proxychains-ng](https://github.com/rofl0r/proxychains-ng) |
| Documentação | [README do projeto](https://github.com/rofl0r/proxychains-ng#readme) |

??? info "Como funciona"

    O Proxychains é um utilitário que força o redirecionamento (*hijacking*) das chamadas de rede de programas ligados dinamicamente para uma cadeia de *proxies* configurados (SOCKS4, SOCKS5 ou HTTP), sem exigir que a aplicação alvo possua suporte nativo a *proxy*. Em baixo nível, a ferramenta opera através da técnica de *interceptação dinâmica de biblioteca* (*LD_PRELOAD* em sistemas Linux), injetando sua própria biblioteca compartilhada (libproxychains) antes da execução do programa.

    Essa biblioteca sobrescreve (*hook*) as chamadas de sistema padrão de rede (como connect()), redirecionando de forma transparente todo o tráfego TCP originalmente destinado a um socket direto através da cadeia de *proxies* definida no arquivo de configuração, o que permite usar outras ferramentas por túneis já estabelecidos (ex: via Chisel ou SSH). UDP e ICMP não são redirecionados, e programas ligados estaticamente podem não funcionar.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Redirecionamento transparente | Fazer programas sem suporte a *proxy* usarem um. |
| Encadeamento | Passar por vários *proxies* em sequência. |
| Quatro modos de cadeia | Escolher como tratar *proxies* fora do ar e a ordem de uso. |
| Integração com SOCKS5 | Usar túneis criados por outras ferramentas, como Chisel, SSH e Ligolo-ng. |

**Escolha quando:** um programa não tiver suporte próprio a *proxy*.

**Prefira outra quando:** precisar criar o túnel: use o [Chisel](#71-chisel).

**Atenção:** Depende de um *proxy* já estabelecido, como um túnel SOCKS5, e só redireciona TCP.

**Sintaxe e Comandos Principais:**

```bash
# Edição do arquivo de configuração para adicionar o proxy SOCKS5 estabelecido (ex: via túnel Chisel/SSH)
sudo nano /etc/proxychains4.conf

# Adicionar ao final do arquivo: socks5 127.0.0.1 1080
# Execução de qualquer comando/ferramenta roteando seu tráfego através da cadeia de proxies configurada
proxychains <comando>

# Exemplo de varredura de portas roteada através do proxy, contra a rede interna alcançada via pivot
proxychains nmap -sT -Pn <rede>
```

**Exemplo de uso:**

**Situação:** Com um *proxy* SOCKS5 do seu laboratório configurado em `/etc/proxychains4.conf`, verificar as portas de uma máquina de testes.

```bash
proxychains nmap -sT -Pn 192.168.20.10
```

**O que observar:** Cada conexão aparece em uma linha com a cadeia de *proxies* usada, seguida do resultado normal do Nmap.

**Veja também:** [Nmap](02-enumeracao-mapeamento-rede.md#21-nmap-network-mapper) (complemento: verifica portas por meio do *proxy*) · [NetExec](05-exploracao-servicos-bancos-dados.md#54-netexec-nxc) (complemento: avalia redes Windows por meio do *proxy*)

## 7.3 Evil-WinRM <span class="tool-version">v4.1</span> { #73-evil-winrm data-toc-label="7.3 Evil-WinRM" }

<span class="tool-tag">windows</span> <span class="tool-tag">rede</span> <span class="tool-tag">terminal</span>

**Para que serve:** Acessar e administrar remotamente máquinas Windows pelo protocolo WinRM.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Acesso interativo a hosts Windows; escopo: *Shell* remota via WinRM (portas 5985/5986) |
| Interface | Terminal |
| Licença | Livre (LGPL-3.0) |
| Sistemas | Linux e Windows |
| No Kali | Já vem instalada (pacote `evil-winrm`) |
| Site oficial | [github.com/Hackplayers/evil-winrm](https://github.com/Hackplayers/evil-winrm) |
| Documentação | [README do projeto](https://github.com/Hackplayers/evil-winrm#readme) |

??? info "Como funciona"

    O Evil-WinRM é um cliente ofensivo em Ruby para o protocolo *Windows Remote Management* (WinRM), que implementa o padrão WS-Management sobre HTTP/HTTPS (portas 5985/5986) para estabelecer sessões de *shell* remota interativa e completa em sistemas Windows, análoga a uma sessão PowerShell legítima e nativa do sistema operacional alvo.

    Em baixo nível, a ferramenta autentica-se via NTLM ou Kerberos (com suporte nativo a *hashes* NTLM para *Pass-the-Hash*, eliminando a necessidade de senha em texto claro) e, uma vez estabelecida a sessão, opera como um cliente WinRM completo, permitindo não apenas a execução de comandos remotos, mas também a carga dinâmica de *scripts* e módulos PowerShell diretamente na memória do processo remoto (*in-memory loading*), sem gravá-los em disco.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| *Shell* interativo | Administrar uma máquina Windows pelo terminal, com histórico e autocompletar. |
| Autenticação flexível | Conectar com senha, *hash* NTLM ou Kerberos. |
| Carregamento de *scripts* | Usar *scripts* PowerShell na sessão remota sem copiá-los antes. |
| Transferência de arquivos | Enviar e baixar arquivos pela própria sessão. |
| Registro da sessão | Guardar em arquivo o que foi feito durante o acesso. |

**Escolha quando:** precisar de um terminal remoto em uma máquina Windows com WinRM.

**Prefira outra quando:** precisar verificar várias máquinas de uma vez: use o [NetExec](05-exploracao-servicos-bancos-dados.md#54-netexec-nxc).

**Atenção:** Exige credenciais válidas e WinRM habilitado no alvo.

**Sintaxe e Comandos Principais:**

```bash
# Conexão autenticada via senha em texto claro
evil-winrm -i <alvo> -u <usuario> -p <senha>

# Conexão autenticada via hash NTLM (Pass-the-Hash), sem necessidade da senha em texto claro
evil-winrm -i <alvo> -u <usuario> -H <hash_ntlm>

# Conexão especificando um diretório local para facilitar o upload/download de scripts e ferramentas
evil-winrm -i <alvo> -u <usuario> -p <senha> -s <diretorio_de_scripts>
```

```text title="Console do evil-winrm"
# Dentro da sessão: lista as funções disponíveis
menu
```

**Exemplo de uso:**

**Situação:** Abrir um terminal remoto em uma máquina Windows do seu laboratório, com WinRM habilitado e uma conta de teste.

```bash
evil-winrm -i 192.168.56.20 -u aluno -p 'SenhaDeTeste'
```

**O que observar:** O *prompt* passa a mostrar `*Evil-WinRM* PS` e o diretório do usuário, indicando que os comandos são executados na máquina remota.

**Veja também:** [Metasploit Framework](05-exploracao-servicos-bancos-dados.md#51-metasploit-framework) (alternativa: módulos para vários sistemas) · [Chisel](#71-chisel) (complemento: cria túneis até redes internas) · [PEASS-ng](06-pos-exploracao-escalonamento.md#61-peas-suite-linpeas-winpeas) (complemento: revisa a configuração da máquina)

## 7.4 socat <span class="tool-version">v1.8.1.3</span> { #74-socat data-toc-label="7.4 socat" }

<span class="tool-tag">rede</span> <span class="tool-tag">terminal</span>

**Para que serve:** Ligar dois pontos de comunicação, como portas, arquivos, programas e conexões TLS.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Redirecionar e converter conexões; escopo: TCP, UDP, TLS, soquetes Unix, arquivos e programas |
| Interface | Terminal |
| Licença | Livre (GPL-2.0) |
| Sistemas | Linux, BSD, macOS, Solaris e Windows (Cygwin) |
| No Kali | Já vem instalada (pacote `socat`) |
| Site oficial | [repo.or.cz/socat.git](https://repo.or.cz/socat.git) |
| Documentação | [Manual do socat](https://manpages.debian.org/unstable/socat/socat.1.en.html) |

??? info "Como funciona"

    O socat abre dois endereços e transfere dados entre eles nos dois sentidos. Cada endereço pode ser de um tipo diferente: porta TCP ou UDP, conexão TLS, soquete Unix, arquivo, programa, terminal ou *proxy*.

    Opções acrescentadas a cada endereço definem detalhes, como restringir a interface de escuta, atender várias conexões ao mesmo tempo ou escolher certificados. Por isso, a mesma ferramenta serve para redirecionar portas, testar serviços e converter protocolos.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Redirecionamento | Levar uma porta local até outra máquina. |
| Teste de conexões | Conversar com um serviço TCP, UDP ou TLS pelo terminal. |
| Conversão | Ligar tipos diferentes, como um soquete Unix e uma porta TCP. |
| TLS | Acrescentar ou retirar a criptografia de uma conexão. |
| Várias conexões | Atender vários clientes ao mesmo tempo. |

**Escolha quando:** precisar ligar ou redirecionar conexões sem instalar um cliente próprio.

**Prefira outra quando:** precisar atravessar redes que só liberam a web: use o [Chisel](#71-chisel).

**Atenção:** Sem a opção `bind`, a porta aberta fica acessível a outras máquinas da rede.

**Sintaxe e Comandos Principais:**

```bash
# Conexão TCP interativa
socat - TCP:<alvo>:<porta>

# Conexão TLS interativa
socat - OPENSSL:<servidor>:<porta>

# Redirecionamento de uma porta local, só para esta máquina
socat TCP-LISTEN:<porta_local>,bind=127.0.0.1,reuseaddr,fork TCP:<alvo>:<porta>

# Conexão a um soquete Unix
socat - UNIX-CONNECT:<soquete>
```

**Exemplo de uso:**

**Situação:** Abrir no seu computador um serviço web de outra máquina do laboratório.

```bash
socat TCP-LISTEN:8080,bind=127.0.0.1,reuseaddr,fork TCP:192.168.56.30:80
```

**O que observar:** Em `http://127.0.0.1:8080`, a resposta vem da outra máquina; o comando continua ativo e atende várias conexões até ser interrompido.

**Veja também:** [Proxychains-ng](#72-proxychains) (alternativa: faz outros programas usarem um *proxy*) · [Wireshark](10-engenharia-reversa-malware.md#103-wireshark) (complemento: mostra o tráfego redirecionado)
