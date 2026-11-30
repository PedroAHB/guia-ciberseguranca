---
description: "Ferramentas para auditoria autorizada de redes sem fio, captura de tráfego e análise de sinais."
---

# 9. Auditoria de Redes Sem Fio (Wireless/RF)

Esta seção desvia-se do paradigma de redes cabeadas (TCP/IP) para operar diretamente na Camada 1 e 2 do modelo OSI, através da manipulação de interfaces de rádio frequência. O foco recai sobre a interceptação passiva de tráfego eletromagnético, a exploração de falhas criptográficas e de implementação nos protocolos de segurança Wi-Fi (WEP/WPA/WPA2/WPS) e a auditoria de outros meios de comunicação sem fio, como Bluetooth.

| Ferramenta | Para que serve | Destaca-se em | Interface | Licença | No Kali |
| --- | --- | --- | --- | --- | --- |
| [Aircrack-ng](#91-aircrack-ng) | Monitorar redes Wi-Fi e avaliar a segurança de WEP, WPA e WPA2. | Auditar a robustez de redes WEP/WPA/WPA2; escopo: camadas 1–2, Wi-Fi 802.11 | Terminal | Livre (GPL-2.0) | Já vem instalada |
| [Wifite](#92-wifite) | Automatizar a avaliação de redes Wi-Fi com outras ferramentas. | Automatizar auditorias de redes sem fio; escopo: orquestração de ferramentas *wireless* | Terminal | Livre (GPL-2.0) | Já vem instalada |
| [Kismet](#93-kismet) | Detectar e monitorar, de forma passiva, redes Wi-Fi, Bluetooth e outros dispositivos sem fio. | Inventário e detecção de redes e dispositivos sem fio; escopo: *Sniffer* passivo multiprotocolo (Wi-Fi, Bluetooth, Zigbee, SDR) | Web | Livre (GPL-2.0) | Já vem instalada |

## 9.1 Aircrack-ng — v1.7 { #91-aircrack-ng }

<span class="tool-tag">wi-fi</span> <span class="tool-tag">senhas</span> <span class="tool-tag">terminal</span>

**Para que serve:** Monitorar redes Wi-Fi e avaliar a segurança de WEP, WPA e WPA2.

| Ficha rápida | |
| --- | --- |
| Interface | Terminal |
| Licença | Livre (GPL-2.0) |
| Sistemas | Linux, Windows e macOS |
| No Kali | Já vem instalada (pacote `aircrack-ng`) |
| Site oficial | [aircrack-ng.org](https://www.aircrack-ng.org/) |
| Documentação | [aircrack-ng.org/documentation.html](https://www.aircrack-ng.org/documentation.html) |

??? info "Como funciona"

    O Aircrack-ng não é uma ferramenta isolada, mas uma suíte completa de utilitários em C, especializada na auditoria de segurança de redes Wi-Fi (802.11), cuja operação fundamental depende da capacidade da placa de rede sem fio de operar em *modo monitor* — um estado de baixo nível no qual a interface captura todos os quadros (*frames*) 802.11 no ar dentro do seu alcance de rádio, incluindo aqueles não destinados ao próprio dispositivo, ao contrário do *modo managed* convencional.

    Composta por ferramentas especializadas e encadeadas (airmon-ng para gerência de interfaces, airodump-ng para captura e despejo de pacotes, aireplay-ng para injeção de pacotes forjados, e aircrack-ng propriamente, o motor de quebra criptográfica), a suíte implementa ataques estatísticos contra a cifra RC4 do WEP e a captura determinística do *4-way handshake* do WPA/WPA2, cuja quebra subsequente depende da derivação criptográfica PBKDF2 contra uma *wordlist*.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Modo monitor | Preparar a placa sem fio para observar redes. |
| Captura de tráfego | Registrar o tráfego 802.11 em arquivos para análise. |
| Injeção de pacotes | Avaliar, em ambiente autorizado, como a rede e os clientes reagem a quadros forjados. |
| Avaliação de chaves | Medir a resistência de chaves WEP e de senhas WPA/WPA2-PSK. |
| Testes de WPS | Verificar a resistência do PIN do WPS. |

**Escolha quando:** quiser controlar cada parte da avaliação de uma rede Wi-Fi.

**Prefira outra quando:** preferir automatizar a avaliação: use o [Wifite](#92-wifite).

**Atenção:** Exige placa com modo monitor; a desautenticação interrompe clientes legítimos.

**Sintaxe e Comandos Principais:**

```bash
# Ativação do modo monitor na interface sem fio, encerrando processos conflitantes previamente
sudo airmon-ng check kill
sudo airmon-ng start [interface_sem_fio]

# Varredura e captura de tráfego de todas as redes próximas visíveis no alcance de rádio
sudo airodump-ng [interface_em_modo_monitor]

# Captura direcionada a uma rede específica (BSSID e canal), salvando os pacotes em arquivo
sudo airodump-ng --bssid [MAC_do_roteador] --channel [canal] -w [arquivo_captura] [interface_em_modo_monitor]

# Injeção de pacotes de desautenticação para forçar a reconexão de um cliente (e captura do handshake)
sudo aireplay-ng --deauth [numero_de_pacotes] -a [MAC_do_roteador] -c [MAC_do_cliente] [interface_em_modo_monitor]

# Quebra offline da senha WPA/WPA2 a partir do handshake capturado, utilizando uma wordlist
aircrack-ng [arquivo_captura.cap] -w [wordlist.txt]
```

**Exemplo de uso:**

**Situação:** Observar as redes Wi-Fi ao redor com uma placa própria em modo monitor.

```bash
sudo airmon-ng start wlan0
sudo airodump-ng wlan0mon
```

**O que observar:** O nome, o canal, a força do sinal e o tipo de criptografia de cada rede; redes com WEP ou abertas merecem correção.

## 9.2 Wifite — v2.8.1 { #92-wifite }

<span class="tool-tag">wi-fi</span> <span class="tool-tag">terminal</span> <span class="tool-tag">automação</span>

**Para que serve:** Automatizar a avaliação de redes Wi-Fi com outras ferramentas.

| Ficha rápida | |
| --- | --- |
| Interface | Terminal |
| Licença | Livre (GPL-2.0) |
| Sistemas | Linux e Android (NetHunter) |
| No Kali | Já vem instalada (pacote `wifite`) |
| Site oficial | [github.com/kimocoder/wifite2](https://github.com/kimocoder/wifite2) |
| Documentação | [README do projeto](https://github.com/kimocoder/wifite2#readme) |

??? info "Como funciona"

    O Wifite é uma ferramenta de automação escrita em Python, projetada para orquestrar o fluxo completo de ataques contra redes sem fio ao encapsular e sequenciar a execução de múltiplas ferramentas subjacentes especializadas (Aircrack-ng, Reaver, Hashcat, entre outras) sob uma única interface de linha de comando simplificada.

    Em baixo nível, a ferramenta automatiza integralmente o ciclo operacional que seria manual no Aircrack-ng: ativação do modo monitor, varredura e listagem de todos os alvos próximos ordenados por força de sinal (RSSI), seleção heurística automática do vetor de ataque mais eficiente disponível para cada rede específica (WPS, captura de *handshake* WPA ou quebra de chave WEP), execução do ataque de desautenticação e, por fim, o encaminhamento automático do artefato capturado para o motor de quebra apropriado.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Automação | Avaliar redes com menos trabalho manual. |
| Seleção de redes | Ordenar redes pela força do sinal e pelo teste mais adequado. |
| Testes de WPS | Verificar falhas e PINs fracos no WPS. |
| Captura de *handshakes* | Obter o material usado para avaliar senhas WPA/WPA2. |
| Organização dos resultados | Guardar capturas e resultados em um diretório da sessão. |

**Escolha quando:** quiser automatizar a avaliação de redes Wi-Fi.

**Prefira outra quando:** quiser controlar cada ferramenta: use o [Aircrack-ng](#91-aircrack-ng).

**Atenção:** A automação ampla pode atingir redes fora do escopo; defina o alvo.

**Sintaxe e Comandos Principais:**

```bash
# Execução padrão, iniciando a varredura interativa de todas as redes próximas disponíveis
sudo wifite

# Execução direcionada a um alvo específico pelo BSSID, ignorando o menu de seleção interativo
sudo wifite --bssid [MAC_do_roteador]

# Execução restringindo o escopo exclusivamente a ataques contra o protocolo WPS
sudo wifite --wps

# Execução em modo não interativo, atacando automaticamente todos os alvos elegíveis sem confirmação manual
sudo wifite --all --kill
```

**Exemplo de uso:**

**Situação:** Avaliar apenas o seu próprio roteador de testes.

```bash
sudo wifite --bssid AA:BB:CC:DD:EE:FF
```

**O que observar:** Os testes executados e o resultado de cada um; se o WPS ou a senha forem fracos, o relatório da sessão mostra onde corrigir.

## 9.3 Kismet — 2025-09-R1 { #93-kismet }

<span class="tool-tag">wi-fi</span> <span class="tool-tag">tráfego</span> <span class="tool-tag">interface-gráfica</span>

**Para que serve:** Detectar e monitorar, de forma passiva, redes Wi-Fi, Bluetooth e outros dispositivos sem fio.

| Ficha rápida | |
| --- | --- |
| Interface | Web |
| Licença | Livre (GPL-2.0) |
| Sistemas | Linux e macOS |
| No Kali | Já vem instalada (pacote `kismet`) |
| Site oficial | [kismetwireless.net](https://www.kismetwireless.net/) |
| Documentação | [kismetwireless.net/docs](https://www.kismetwireless.net/docs/) |

??? info "Como funciona"

    O Kismet é um *framework* de detecção, coleta e análise de redes sem fio, desenvolvido em C++, que opera como um *sniffer* passivo multiplataforma e multiprotocolo (802.11 Wi-Fi, Bluetooth Classic/BLE, Zigbee, RFID e Sistemas de Rádio Definido por Software - SDR).

    Diferente do Aircrack-ng, cuja arquitetura é centrada primariamente em quebra criptográfica ativa, o Kismet é arquitetado como uma plataforma de inteligência de sinais (*Signals Intelligence*/SIGINT) contínua e passiva, empregando um modelo *servidor-cliente*: um processo *backend* (kismet_server) gerencia múltiplas fontes de captura simultâneas (várias placas Wi-Fi, dongles Bluetooth, receptores SDR) e agrega os dados em um banco relacional (SQLite), enquanto a interface web (kismet_client, acessível via navegador) exibe visualizações em tempo real, incluindo detecção heurística de anomalias como *rogue access points*, ataques de desautenticação em andamento e dispositivos realizando *fingerprinting* via *probe requests*.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Vários protocolos | Observar Wi-Fi, Bluetooth e Zigbee ao mesmo tempo, de forma passiva. |
| Alertas | Perceber pontos de acesso falsos, redes duplicadas e desautenticações. |
| Identificação de dispositivos | Reconhecer aparelhos pelo comportamento e por padrões de MAC. |
| Interface web | Ver dados, mapas e histórico no navegador. |
| *Plugins* | Acrescentar fontes de captura, como receptores SDR. |

**Escolha quando:** quiser monitorar redes e dispositivos sem fio de forma passiva.

**Prefira outra quando:** precisar avaliar a senha de uma rede Wi-Fi: use o [Aircrack-ng](#91-aircrack-ng).

**Atenção:** Captura tráfego de terceiros dentro do alcance do rádio.

**Sintaxe e Comandos Principais:**

```bash
# Inicialização do servidor especificando a interface de captura sem fio a ser utilizada
sudo kismet -c [interface_sem_fio]

# Inicialização com múltiplas fontes de captura simultâneas (ex: Wi-Fi e Bluetooth)
sudo kismet -c [interface_wifi] -c [interface_bluetooth]

# Acesso à interface web de visualização e análise (padrão: porta 2501)
# Navegador: http://localhost:2501
# Consulta programática direta aos dispositivos detectados via API REST do Kismet
curl -s http://localhost:2501/devices/all_devices.json -u [usuario]:[senha]
```

**Exemplo de uso:**

**Situação:** Monitorar de forma passiva as redes sem fio do seu ambiente.

```bash
sudo kismet -c wlan0
```

**O que observar:** Em `http://localhost:2501`, a lista de redes e dispositivos e os alertas, como redes com o mesmo nome em equipamentos diferentes.
