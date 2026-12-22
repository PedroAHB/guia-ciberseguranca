---
description: "Ferramentas para descobrir dispositivos, portas, serviços e sistemas em uma rede: para que servem e quando usar cada uma."
revisado: 2026-12-22
---

# 2. Enumeração Ativa e Mapeamento de Rede

Reúne ferramentas que descobrem dispositivos, portas e serviços em uma rede. Administradores as usam para inventário e diagnóstico, e auditores, para conferir o que está exposto. Nmap traz mais detalhes, Masscan prioriza a velocidade em faixas grandes, Netdiscover encontra dispositivos na rede local e Legion reúne várias ferramentas em uma interface gráfica.

!!! warning "Exija autorização e controle a intensidade"
    Varreduras ativas geram tráfego diretamente contra o ambiente avaliado. Confirme o escopo por escrito, defina limites de taxa e acompanhe a disponibilidade dos serviços críticos durante a execução.

<!-- gerado: tabela -->

| Ferramenta | Para que serve | Destaca-se em | Interface | Licença | No Kali |
| --- | --- | --- | --- | --- | --- |
| [Nmap](#21-nmap-network-mapper) | Descobrir dispositivos, portas abertas, serviços e sistemas operacionais em uma rede. | Descoberta detalhada, versões, SO e NSE; escopo: camadas 3–7 | Terminal (gráfica com o Zenmap) | Livre, com licença própria (NPSL) | Já vem instalada |
| [Masscan](#22-masscan) | Varrer portas em faixas de rede muito grandes com alta velocidade. | Varredura de portas em alta velocidade; escopo: camadas 3–4, grande escala | Terminal | Livre (AGPL-3.0) | Já vem instalada |
| [Netdiscover](#23-netdiscover) | Encontrar dispositivos ativos na rede local por meio do protocolo ARP. | Descoberta ARP ativa ou passiva; escopo: camada 2, rede local | Terminal | Livre (GPL-3.0) | Já vem instalada |
| [Legion](#24-legion) | Reunir várias ferramentas de varredura de rede em uma interface gráfica. | Centralizar enumeração e evidências; escopo: orquestração no navegador | Web (gráfica até a versão 0.7) | Livre (GPL-3.0) | Já vem instalada |

<!-- /gerado -->

**Também úteis nesta categoria:** [Wireshark](10-engenharia-reversa-malware.md#103-wireshark), para capturar e analisar em detalhes o tráfego da rede.

## 2.1 Nmap (Network Mapper) <span class="tool-version">v7.993</span> { #21-nmap-network-mapper data-toc-label="2.1 Nmap" }

<span class="tool-tag">rede</span> <span class="tool-tag">vulnerabilidades</span> <span class="tool-tag">terminal</span>

**Para que serve:** Descobrir dispositivos, portas abertas, serviços e sistemas operacionais em uma rede.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Descoberta detalhada, versões, SO e NSE; escopo: camadas 3–7 |
| Interface | Terminal (gráfica com o Zenmap) |
| Licença | Livre, com licença própria (NPSL) |
| Sistemas | Linux, Windows e macOS |
| No Kali | Já vem instalada (pacote `nmap`) |
| Site oficial | [nmap.org](https://nmap.org/) |
| Documentação | [nmap.org/docs.html](https://nmap.org/docs.html) |

??? info "Como funciona"

    Nmap é um utilitário de código aberto para exploração de rede e auditoria de segurança. Em baixo nível, opera manipulando *sockets* brutos (*Raw Sockets*) para forjar pacotes customizados nas camadas 3 (Rede) e 4 (Transporte) do modelo OSI.

    Através da análise determinística e probabilística dos pacotes de resposta (como *flags* TCP SYN/ACK/RST, mensagens ICMP e peculiaridades do *Initial Sequence Number* - ISN), a ferramenta infere o estado das portas e a identidade do *stack* TCP/IP do alvo. Além do mapeamento, o Nmap integra um motor de execução (NSE - *Nmap Scripting Engine*) baseado na linguagem Lua, expandindo sua capacidade para auditoria automatizada e detecção de vulnerabilidades (*CVEs*).

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Descoberta de *hosts* | Saber quais dispositivos estão ativos na rede. |
| Vários tipos de varredura | Identificar portas abertas, fechadas ou filtradas, em TCP e UDP, em diferentes situações de rede. |
| Detecção de versões | Fazer o inventário dos serviços em execução e de suas versões. |
| *Scripts* NSE | Automatizar verificações adicionais com centenas de *scripts* prontos, separados por categoria. |
| Ajuste de ritmo e de pacotes | Controlar velocidade, fragmentação e tamanho dos pacotes e avaliar a reação de *firewalls* e IDS/IPS. |

**Escolha quando:** precisar de detalhes sobre dispositivos, portas e serviços de uma rede.

**Prefira outra quando:** só precisar verificar portas em faixas enormes com rapidez: use o [Masscan](#22-masscan).

**Atenção:** Varreduras agressivas podem gerar alertas ou impacto.

**Sintaxe e Comandos Principais:**

```bash
# Varredura de descobrimento de rede (Ping Sweep via ARP/ICMP) sem port scan
nmap -sn 192.168.1.0/24

# Varredura TCP SYN furtiva padrão (requer privilégios de root)
sudo nmap -sS <alvo>

# Varredura Agressiva (Detecção de SO, Versões, Scripting padrão e Traceroute)
sudo nmap -A <alvo>

# Varredura completa (65535 portas), extração de versões e exportação de relatórios
sudo nmap -sS -p- -sV <alvo> -oA <arquivo>
```

**Exemplo de uso:**

**Situação:** Fazer o inventário dos serviços de uma rede do seu laboratório.

```bash
sudo nmap -sS -p- -sV 192.168.56.0/24 -oA inventario_lab
```

**O que observar:** Para cada dispositivo, as portas abertas e a versão de cada serviço; o resultado também fica salvo em três formatos.

**Veja também:** [Netdiscover](#23-netdiscover) (alternativa: lista dispositivos da rede local por ARP) · [Legion](#24-legion) (complemento: reúne resultados em um painel) · [Wireshark](10-engenharia-reversa-malware.md#103-wireshark) (complemento: mostra o tráfego em detalhes)

## 2.2 Masscan <span class="tool-version">v1.3.2</span> { #22-masscan data-toc-label="2.2 Masscan" }

<span class="tool-tag">rede</span> <span class="tool-tag">terminal</span>

**Para que serve:** Varrer portas em faixas de rede muito grandes com alta velocidade.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Varredura de portas em alta velocidade; escopo: camadas 3–4, grande escala |
| Interface | Terminal |
| Licença | Livre (AGPL-3.0) |
| Sistemas | Linux, Windows e macOS |
| No Kali | Já vem instalada (pacote `masscan`) |
| Site oficial | [github.com/robertdavidgraham/masscan](https://github.com/robertdavidgraham/masscan) |
| Documentação | [Manual do projeto](https://github.com/robertdavidgraham/masscan/blob/master/doc/masscan.8.markdown) |

??? info "Como funciona"

    O Masscan é um *scanner* de portas TCP/UDP assíncrono arquitetado para varreduras de escopo global (ex: mapeamento de todo o espaço de endereçamento IPv4). Diferente do Nmap, que interage com a pilha TCP/IP do *kernel* do sistema operacional e aloca recursos para gerenciar o estado de cada conexão, o Masscan implementa sua própria micro-pilha TCP/IP em espaço de usuário (*user-space*).

    Operando de forma estritamente assíncrona via *raw sockets* (e suportando *drivers* de captura otimizados como o PF_RING), ele separa as *threads* de transmissão e recepção. Isso permite o envio ininterrupto de pacotes SYN e o processamento reativo de respostas SYN/ACK de forma independente, atingindo taxas teóricas de até 10 milhões de pacotes por segundo.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Transmissão assíncrona | Verificar muitos endereços em pouco tempo. |
| Limite de pacotes por segundo | Controlar o uso da banda e evitar sobrecarregar a rede. |
| Compatibilidade com o Nmap | Aproveitar sintaxe e formatos conhecidos e levar os resultados para outras ferramentas (XML, Grepable e JSON). |
| Captura de *banners* | Ver, em larga escala, a identificação que os serviços anunciam. |
| Pausa e retomada | Interromper varreduras longas e continuar depois, sem recomeçar. |

**Escolha quando:** o objetivo for verificar portas em faixas muito grandes com velocidade.

**Prefira outra quando:** precisar de versões, sistema operacional ou verificações detalhadas: use o [Nmap](#21-nmap-network-mapper).

**Atenção:** Taxas elevadas podem saturar links e equipamentos.

**Sintaxe e Comandos Principais:**

```bash
# Varredura de uma porta específica em um bloco de rede definindo a taxa (ex: 10.000 pacotes/segundo)
sudo masscan -p<porta> <rede> --rate=<numero_de_pacotes>

# Varredura das portas mais comuns em múltiplos blocos, com exportação no formato Grepable
sudo masscan --top-ports 100 10.0.0.0/8 192.168.0.0/16 --rate=100000 -oG <resultado.grep>
```

**Exemplo de uso:**

**Situação:** Verificar duas portas em toda a rede do seu laboratório, com ritmo controlado.

```bash
sudo masscan -p22,3389 192.168.56.0/24 --rate=1000 -oG portas_lab.grep
```

**O que observar:** As portas abertas encontradas e o progresso da varredura; o arquivo gerado pode ser lido por outras ferramentas.

**Veja também:** [Legion](#24-legion) (alternativa: varredura em painel no navegador) · [Netdiscover](#23-netdiscover) (complemento: lista dispositivos da rede local por ARP)

## 2.3 Netdiscover <span class="tool-version">v0.21</span> { #23-netdiscover data-toc-label="2.3 Netdiscover" }

<span class="tool-tag">rede</span> <span class="tool-tag">terminal</span>

**Para que serve:** Encontrar dispositivos ativos na rede local por meio do protocolo ARP.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Descoberta ARP ativa ou passiva; escopo: camada 2, rede local |
| Interface | Terminal |
| Licença | Livre (GPL-3.0) |
| Sistemas | Linux (outros: não confirmado) |
| No Kali | Já vem instalada (pacote `netdiscover`) |
| Site oficial | [github.com/netdiscover-scanner/netdiscover](https://github.com/netdiscover-scanner/netdiscover) |
| Documentação | [kali.org/tools/netdiscover](https://www.kali.org/tools/netdiscover/) |

??? info "Como funciona"

    Operando exclusivamente na Camada 2 (Enlace de Dados) do modelo OSI, o Netdiscover é uma ferramenta projetada para a identificação de *hosts* vivos em redes locais (LANs) utilizando o protocolo ARP (*Address Resolution Protocol*). Diferente de varredores tradicionais que operam nas camadas 3 e 4 via ICMP ou TCP/UDP, o Netdiscover não depende de roteamento.

    Ele identifica ativos injetando requisições ARP no domínio de *broadcast* (modo ativo) ou interceptando tráfego ARP preexistente (modo passivo). Como o tráfego ARP é fundamental para a comunicação em rede local e raramente filtrado por *firewalls* de *host* (como o Windows Defender Firewall), o Netdiscover encontra também dispositivos que não respondem a ICMP ou TCP.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Modos ativo e passivo | Encontrar dispositivos perguntando na rede ou apenas escutando o tráfego. |
| Identificação do fabricante | Reconhecer o tipo provável de cada dispositivo pelo fabricante da placa de rede. |

**Escolha quando:** quiser listar rapidamente os dispositivos da rede local.

**Prefira outra quando:** precisar ver portas e serviços ou alcançar outras redes: use o [Nmap](#21-nmap-network-mapper).

**Atenção:** Limitado ao domínio de broadcast.

**Sintaxe e Comandos Principais:**

```bash
# Varredura ativa em uma sub-rede específica (requer privilégios de root)
sudo netdiscover -r <rede>

# Varredura ativa especificando a interface de rede (ex: eth0 ou wlan0)
sudo netdiscover -i <interface> -r <rede>

# Modo de escuta passiva (não envia pacotes, apenas analisa o tráfego ARP local)
sudo netdiscover -p -i <interface>
```

**Exemplo de uso:**

**Situação:** Descobrir dispositivos da rede do seu laboratório apenas escutando o tráfego.

```bash
sudo netdiscover -p -i eth0
```

**O que observar:** A tabela cresce com IP, MAC e fabricante conforme os dispositivos se comunicam; nenhum pacote é enviado.

**Veja também:** [Masscan](#22-masscan) (complemento: verifica portas em faixas grandes) · [Kismet](09-auditoria-redes-wireless.md#93-kismet) (complemento: mostra dispositivos sem fio ao redor) · [Wireshark](10-engenharia-reversa-malware.md#103-wireshark) (complemento: detalha o tráfego da rede)

## 2.4 Legion <span class="tool-version">v0.8.1</span> { #24-legion data-toc-label="2.4 Legion" }

<span class="tool-tag">rede</span> <span class="tool-tag">vulnerabilidades</span> <span class="tool-tag">interface-gráfica</span> <span class="tool-tag">automação</span>

**Para que serve:** Reunir várias ferramentas de varredura de rede em uma interface gráfica.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Centralizar enumeração e evidências; escopo: orquestração no navegador |
| Interface | Web (gráfica até a versão 0.7) |
| Licença | Livre (GPL-3.0) |
| Sistemas | Linux (outros: não confirmado) |
| No Kali | Já vem instalada (pacote `legion`) |
| Site oficial | [github.com/Hackman238/legion](https://github.com/Hackman238/legion) |
| Documentação | [README do projeto](https://github.com/Hackman238/legion#readme) |

??? info "Como funciona"

    O Legion é uma plataforma em Python que aciona outras ferramentas de varredura (como Nmap, Nuclei, ffuf, WhatWeb, enum4linux-ng, SMBMap e WPScan) e reúne os resultados em um projeto. Desde a versão 0.8, a interface principal é um painel no navegador; até a 0.7, que é a do Kali, há também a interface gráfica em Qt.

    Sua arquitetura baseia-se em execução sensível ao contexto (*context-aware automation*): ao identificar um serviço específico em uma porta (ex: HTTP na porta 80), o *framework* dinamicamente sugere e automatiza a execução de *scripts* e varreduras direcionadas exclusivamente àquele protocolo.

    Em baixo nível, ele abstrai a sintaxe complexa de múltiplos utilitários de linha de comando, estruturando os retornos padrão (*stdout/stderr*) em um banco de dados relacional local (SQLite) para centralização de evidências e gerenciamento de estado do projeto.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Painel no navegador | Navegar por *hosts*, portas, serviços e vulnerabilidades em um só lugar. |
| Execução modular de ferramentas | Acionar a ferramenta adequada a cada serviço encontrado. |
| Aprovação de ações | Rever e aprovar ações de risco antes que sejam executadas. |
| Registro centralizado | Guardar saídas e evidências para montar relatórios. |

**Escolha quando:** preferir uma interface gráfica que reúna várias ferramentas.

**Prefira outra quando:** quiser controlar cada varredura no terminal: use o [Nmap](#21-nmap-network-mapper).

**Atenção:** Automação deve ser revisada antes da execução.

**Sintaxe e Comandos Principais:** O uso normal é pelo painel no navegador; o terminal serve para iniciá-lo, com privilégios elevados para as varreduras que usam *raw sockets*.

```bash
# Inicialização do painel (padrão: http://127.0.0.1:5000); requer root para varreduras furtivas e de SO
sudo legion --web
```

**Exemplo de uso:**

**Situação:** Analisar uma rede do seu laboratório em interface gráfica.

```bash
sudo legion --web
```

**O que observar:** Em `http://127.0.0.1:5000`, ao adicionar a rede ao escopo, os dispositivos aparecem com suas portas e serviços, e cada ferramenta acionada mostra a própria saída.

**Veja também:** [Masscan](#22-masscan) (alternativa: varredura rápida de portas no terminal) · [OpenVAS/GVM](03-analise-vulnerabilidades.md#33-openvas-greenbone-vulnerability-management) (alternativa: gestão de vulnerabilidades em interface web) · [Nuclei](03-analise-vulnerabilidades.md#31-nuclei) (complemento: verificações com modelos prontos)
