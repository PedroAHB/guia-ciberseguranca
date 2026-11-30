---
description: "Ferramentas de enumeração ativa e mapeamento de redes, hosts, portas, serviços e sistemas operacionais."
---

# 2. Enumeração Ativa e Mapeamento de Rede

Diferente do reconhecimento passivo, esta fase exige interação direta com a infraestrutura do alvo. O objetivo é enviar pacotes de rede forjados e analisar as respostas para mapear a topologia, identificar *hosts* vivos, determinar o estado de portas (abertas, fechadas, filtradas por *firewalls*) e realizar o *fingerprinting* de serviços e sistemas operacionais.

!!! warning "Exija autorização e controle a intensidade"
    Varreduras ativas geram tráfego diretamente contra o ambiente avaliado. Confirme o escopo por escrito, defina limites de taxa e acompanhe a disponibilidade dos serviços críticos durante a execução.

| Ferramenta | Camada/escopo principal | Melhor aplicação | Principal cuidado | No Kali |
| --- | --- | --- | --- | --- |
| Nmap | Camadas 3–7 | Descoberta detalhada, versões, SO e NSE | Varreduras agressivas podem gerar alertas ou impacto | Já vem instalada |
| Masscan | Camadas 3–4, grande escala | Triagem extremamente rápida de portas | Taxas elevadas podem saturar links e equipamentos | Já vem instalada |
| Netdiscover | Camada 2, rede local | Descoberta ARP ativa ou passiva | Limitado ao domínio de broadcast | Já vem instalada |
| Legion | Orquestração gráfica | Centralizar enumeração e evidências | Automação deve ser revisada antes da execução | Já vem instalada |

## 2.1 Nmap (Network Mapper) — v7.99 { #21-nmap-network-mapper }

<span class="tool-tag">rede</span> <span class="tool-tag">vulnerabilidades</span> <span class="tool-tag">terminal</span>

**Para que serve:** Descobrir dispositivos, portas abertas, serviços e sistemas operacionais em uma rede.

| Ficha rápida | |
| --- | --- |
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

**Sintaxe e Comandos Principais:**

```bash
# Varredura de descobrimento de rede (Ping Sweep via ARP/ICMP) sem port scan
nmap -sn 192.168.1.0/24

# Varredura TCP SYN furtiva padrão (requer privilégios de root)
sudo nmap -sS [alvo_ou_IP]

# Varredura Agressiva (Detecção de SO, Versões, Scripting padrão e Traceroute)
sudo nmap -A [alvo_ou_IP]

# Varredura completa (65535 portas), extração de versões e exportação de relatórios
sudo nmap -sS -p- -sV [alvo_ou_IP] -oA [nome_do_arquivo_saida]
```

**Exemplo Prático de Aplicação:**

- **Cenário:** Durante um engajamento de *Internal Pentest*, o analista obteve acesso à VLAN corporativa interna de servidores (10.0.5.0/24). A prioridade é mapear rapidamente todos os *hosts* vivos, descobrir todas as portas TCP abertas e identificar as versões exatas dos serviços para posterior pesquisa de *exploits* no Metasploit, garantindo que os artefatos fiquem salvos para documentação.
- **Comando Executado:**

```bash
sudo nmap -sS -p- -sV -O --min-rate 1000 10.0.5.0/24 -oA recon_interna_vlan5
```

- **Resultado Esperado:** O comando enviará pacotes SYN massivos de forma assíncrona (garantindo o envio mínimo de 1000 pacotes por segundo via --min-rate) para todas as 65.535 portas (-p-) de cada IP vivo na sub-rede. Ele aplicará assinaturas para descobrir o Sistema Operacional (-O) e as versões dos serviços (-sV). O resultado será exportado em três formatos distintos (XML, formato Nmap e formato *Grepable*) utilizando o prefixo recon_interna_vlan5, facilitando a integração contínua na esteira de auditoria.

## 2.2 Masscan — v1.3.2 { #22-masscan }

<span class="tool-tag">rede</span> <span class="tool-tag">terminal</span>

**Para que serve:** Varrer portas em faixas de rede muito grandes com alta velocidade.

| Ficha rápida | |
| --- | --- |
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

**Sintaxe e Comandos Principais:**

```bash
# Varredura de uma porta específica em um bloco de rede definindo a taxa (ex: 10.000 pacotes/segundo)
sudo masscan -p[porta] [bloco_IP_ou_CIDR] --rate=[numero_de_pacotes]

# Varredura das portas mais comuns em múltiplos blocos, com exportação no formato Grepable
sudo masscan --top-ports 100 10.0.0.0/8 192.168.0.0/16 --rate=100000 -oG [arquivo.grep]
```

**Exemplo Prático de Aplicação:**

- **Cenário:** Durante um engajamento de *Red Teaming* ou análise de superfície de ataque externa de um grande provedor de serviços, o analista recebe um escopo abrangendo um bloco de endereços /16 (65.536 IPs). O objetivo primário e imediato é identificar todos os *hosts* que possuem serviços de administração remota expostos para a internet (RDP - 3389 e SSH - 22), operando em velocidade máxima antes de aplicar varreduras de vulnerabilidades mais lentas (via [Nmap](#21-nmap-network-mapper)).
- **Comando Executado:**

```bash
sudo masscan -p22,3389 198.18.0.0/16 --rate=50000 -oG recon_massivo_admin.grep
```

- **Resultado Esperado:** O Masscan processará todos os endereços do bloco /16 focado estritamente nas portas 22 e 3389, transmitindo a uma taxa constante de 50.000 pacotes por segundo. A execução será concluída em poucos segundos. Os IPs que responderem positivamente terão seus registros (IP e porta aberta) salvos no arquivo recon_massivo_admin.grep, fornecendo uma sub-lista de alvos refinada para a próxima etapa da auditoria.

## 2.3 Netdiscover — v0.21 { #23-netdiscover }

<span class="tool-tag">rede</span> <span class="tool-tag">terminal</span>

**Para que serve:** Encontrar dispositivos ativos na rede local por meio do protocolo ARP.

| Ficha rápida | |
| --- | --- |
| Interface | Terminal |
| Licença | Livre (GPL-3.0) |
| Sistemas | Linux (outros: não confirmado) |
| No Kali | Já vem instalada (pacote `netdiscover`) |
| Site oficial | [github.com/netdiscover-scanner/netdiscover](https://github.com/netdiscover-scanner/netdiscover) |
| Documentação | [kali.org/tools/netdiscover](https://www.kali.org/tools/netdiscover/) |

??? info "Como funciona"

    Operando exclusivamente na Camada 2 (Enlace de Dados) do modelo OSI, o Netdiscover é uma ferramenta projetada para a identificação de *hosts* vivos em redes locais (LANs) utilizando o protocolo ARP (*Address Resolution Protocol*). Diferente de varredores tradicionais que operam nas camadas 3 e 4 via ICMP ou TCP/UDP, o Netdiscover não depende de roteamento.

    Ele identifica ativos injetando requisições ARP no domínio de *broadcast* (modo ativo) ou interceptando tráfego ARP preexistente (modo passivo). Como o tráfego ARP é fundamental para a comunicação em rede local e raramente filtrado por *firewalls* de *host* (como o Windows Defender Firewall), o Netdiscover é altamente eficaz para mapear ativos antes da execução de varreduras de portas em camadas superiores.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Modos ativo e passivo | Encontrar dispositivos perguntando na rede ou apenas escutando o tráfego. |
| Identificação do fabricante | Reconhecer o tipo provável de cada dispositivo pelo fabricante da placa de rede. |

**Escolha quando:** quiser listar rapidamente os dispositivos da rede local.

**Prefira outra quando:** precisar ver portas e serviços ou alcançar outras redes: use o [Nmap](#21-nmap-network-mapper).

**Sintaxe e Comandos Principais:**

```bash
# Varredura ativa em uma sub-rede específica (requer privilégios de root)
sudo netdiscover -r [bloco_IP_ou_CIDR]

# Varredura ativa especificando a interface de rede (ex: eth0 ou wlan0)
sudo netdiscover -i [interface] -r [bloco_IP_ou_CIDR]

# Modo de escuta passiva (não envia pacotes, apenas analisa o tráfego ARP local)
sudo netdiscover -p -i [interface]
```

**Exemplo Prático de Aplicação:**

- **Cenário:** Em um engajamento de *Physical Penetration Testing* ou após comprometer um dispositivo na rede interna (ex: via *pivot* de uma máquina Windows), o analista precisa mapear os *hosts* da VLAN corporativa 192.168.10.0/24. O ambiente possui um IPS rigoroso (*Intrusion Prevention System*) que bloqueia varreduras ICMP/TCP de imediato. A prioridade é obter uma lista silenciosa de endereços IP e MACs vivos antes de lançar ataques direcionados.
- **Comando Executado:**

```bash
sudo netdiscover -p -i eth0
```

- **Resultado Esperado:** A placa de rede eth0 entrará em modo promíscuo, escutando passivamente os anúncios ARP pela rede sem transmitir um único pacote. A ferramenta construirá em tempo real uma tabela contendo os IPs, endereços MAC associados e o fabricante do *hardware* de cada *host* ativo na rede que esteja transmitindo dados.

## 2.4 Legion — v0.7.0 { #24-legion }

<span class="tool-tag">rede</span> <span class="tool-tag">vulnerabilidades</span> <span class="tool-tag">interface-gráfica</span> <span class="tool-tag">automação</span>

**Para que serve:** Reunir várias ferramentas de varredura de rede em uma interface gráfica.

| Ficha rápida | |
| --- | --- |
| Interface | Gráfica e web |
| Licença | Livre (GPL-3.0) |
| Sistemas | Linux (outros: não confirmado) |
| No Kali | Já vem instalada (pacote `legion`) |
| Site oficial | [github.com/Hackman238/legion](https://github.com/Hackman238/legion) |
| Documentação | [README do projeto](https://github.com/Hackman238/legion#readme) |

??? info "Como funciona"

    O Legion é um *framework* de *penetration testing* semi-automatizado, com interface gráfica desenvolvida em Python (via PyQt), que atua como um orquestrador para diversas ferramentas subjacentes de varredura e exploração (como Nmap, Masscan, Nikto, Dirb, Enum4linux e Hydra).

    Sua arquitetura baseia-se em execução sensível ao contexto (*context-aware automation*): ao identificar um serviço específico em uma porta (ex: HTTP na porta 80), o *framework* dinamicamente sugere e automatiza a execução de *scripts* e varreduras direcionadas exclusivamente àquele protocolo.

    Em baixo nível, ele abstrai a sintaxe complexa de múltiplos utilitários de linha de comando, estruturando os retornos padrão (*stdout/stderr*) em um banco de dados relacional local (SQLite) para centralização de evidências e gerenciamento de estado do projeto.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Interface gráfica em árvore | Navegar por *hosts*, portas, serviços e vulnerabilidades em um só lugar. |
| Execução modular de ferramentas | Acionar a ferramenta adequada a cada serviço encontrado. |
| Intensidade ajustável | Escolher varreduras mais leves ou mais completas e reduzir o risco de afetar serviços. |
| Registro centralizado | Guardar saídas e evidências para montar relatórios. |

**Escolha quando:** preferir uma interface gráfica que reúna várias ferramentas.

**Prefira outra quando:** quiser controlar cada varredura no terminal: use o [Nmap](#21-nmap-network-mapper).

**Sintaxe e Comandos Principais:** Sendo uma aplicação estritamente gráfica, a interação via CLI é limitada à inicialização com privilégios elevados para garantir o funcionamento adequado dos manipuladores de rede (*raw sockets*) do Nmap e Masscan.

```bash
# Inicialização do framework (requer privilégios de root para varreduras furtivas e de SO)
sudo legion
```

**Exemplo Prático de Aplicação:**

- **Cenário:** Um auditor de segurança recebe um escopo de 50 servidores corporativos mesclados (Windows e Linux). Para otimizar o tempo de *assessment* e evitar a digitação manual de dezenas de comandos para cada serviço descoberto (ex: mapeamento SMB, *fuzzing* web, tentativas de login anônimo via FTP), ele opta por uma abordagem orquestrada que centralize os dados para facilitar a escrita do relatório final.
- **Execução Prática:** O analista abre o terminal e executa sudo legion. Na interface gráfica, adiciona a sub-rede 10.0.10.0/24 ao escopo e inicia uma varredura padrão.
- **Resultado Esperado:** O Legion executará o Nmap em *background*. Assim que descobrir, por exemplo, a porta 445 aberta em um *host*, ele automaticamente ativará *scripts* NSE do Nmap para enumeração de SMB e rodará o enum4linux contra aquele IP específico. O analista poderá navegar pela GUI e clicar no *host* para ler os resultados estruturados de todas essas ferramentas simultaneamente em um único painel.
