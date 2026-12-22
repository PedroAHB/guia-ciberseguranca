---
description: "Ferramentas para monitorar e avaliar redes Wi-Fi e dispositivos sem fio: para que servem e quando usar cada uma."
revisado: 2026-12-22
---

# 9. Auditoria de Redes Sem Fio (Wireless/RF)

Reúne ferramentas que observam e avaliam redes Wi-Fi e outros dispositivos sem fio. Administradores as usam para conferir a segurança da própria rede e encontrar equipamentos desconhecidos, e também servem a auditorias e estudo. Aircrack-ng dá controle sobre cada parte da avaliação, Wifite automatiza o trabalho e Kismet monitora de forma passiva.

<!-- gerado: tabela -->

| Ferramenta | Para que serve | Destaca-se em | Interface | Licença | No Kali |
| --- | --- | --- | --- | --- | --- |
| [Aircrack-ng](#91-aircrack-ng) | Monitorar redes Wi-Fi e avaliar a segurança de WEP, WPA e WPA2. | Auditar a robustez de redes WEP/WPA/WPA2; escopo: camadas 1–2, Wi-Fi 802.11 | Terminal | Livre (GPL-2.0) | Já vem instalada |
| [Wifite](#92-wifite) | Automatizar a avaliação de redes Wi-Fi com outras ferramentas. | Automatizar auditorias de redes sem fio; escopo: orquestração de ferramentas *wireless* | Terminal | Livre (GPL-2.0) | Já vem instalada |
| [Kismet](#93-kismet) | Detectar e monitorar, de forma passiva, redes Wi-Fi, Bluetooth e outros dispositivos sem fio. | Inventário e detecção de redes e dispositivos sem fio; escopo: *Sniffer* passivo multiprotocolo (Wi-Fi, Bluetooth, Zigbee, SDR) | Web | Livre (GPL-2.0) | Já vem instalada |

<!-- /gerado -->

## 9.1 Aircrack-ng <span class="tool-version">v1.7</span> { #91-aircrack-ng data-toc-label="9.1 Aircrack-ng" }

<span class="tool-tag">wi-fi</span> <span class="tool-tag">senhas</span> <span class="tool-tag">terminal</span>

**Para que serve:** Monitorar redes Wi-Fi e avaliar a segurança de WEP, WPA e WPA2.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Auditar a robustez de redes WEP/WPA/WPA2; escopo: camadas 1–2, Wi-Fi 802.11 |
| Interface | Terminal |
| Licença | Livre (GPL-2.0) |
| Sistemas | Linux, Windows e macOS |
| No Kali | Já vem instalada (pacote `aircrack-ng`) |
| Site oficial | [aircrack-ng.org](https://www.aircrack-ng.org/) |
| Documentação | [aircrack-ng.org/documentation.html](https://www.aircrack-ng.org/documentation.html) |

??? info "Como funciona"

    O Aircrack-ng é um conjunto de utilitários, a maior parte em C, para a auditoria de segurança de redes Wi-Fi (802.11), cuja operação fundamental depende da capacidade da placa de rede sem fio de operar em *modo monitor* — um estado de baixo nível no qual a interface captura todos os quadros (*frames*) 802.11 no ar dentro do seu alcance de rádio, incluindo aqueles não destinados ao próprio dispositivo, ao contrário do *modo managed* convencional.

    Composta por ferramentas especializadas e encadeadas (airmon-ng para gerência de interfaces, airodump-ng para captura e despejo de pacotes, aireplay-ng para injeção de pacotes forjados, e aircrack-ng propriamente, o motor de quebra criptográfica), a suíte implementa ataques estatísticos contra a cifra RC4 do WEP e a captura determinística do *4-way handshake* do WPA/WPA2, cuja quebra subsequente depende da derivação criptográfica PBKDF2 contra uma *wordlist*.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Modo monitor | Preparar a placa sem fio para observar redes. |
| Captura de tráfego | Registrar o tráfego 802.11 em arquivos para análise. |
| Injeção de pacotes | Avaliar, em ambiente autorizado, como a rede e os clientes reagem a quadros forjados. |
| Avaliação de chaves | Medir a resistência de chaves WEP e de senhas WPA/WPA2-PSK. |
| Informações de WPS | Ver quais redes anunciam WPS, a versão e se a configuração está bloqueada. |

**Escolha quando:** quiser controlar cada parte da avaliação de uma rede Wi-Fi.

**Prefira outra quando:** preferir automatizar a avaliação: use o [Wifite](#92-wifite).

**Atenção:** Exige placa com modo monitor; a desautenticação interrompe clientes legítimos.

**Sintaxe e Comandos Principais:**

```bash
# Ativação do modo monitor na interface sem fio, encerrando processos conflitantes previamente
sudo airmon-ng check kill
sudo airmon-ng start <interface_wifi>

# Varredura e captura de tráfego de todas as redes próximas visíveis no alcance de rádio
sudo airodump-ng <interface_monitor>

# Captura direcionada a uma rede específica (BSSID e canal), salvando os pacotes em arquivo
sudo airodump-ng --bssid <mac_do_roteador> --channel <canal> -w <captura> <interface_monitor>

# Injeção de pacotes de desautenticação para forçar a reconexão de um cliente (e captura do handshake)
sudo aireplay-ng --deauth <numero_de_pacotes> -a <mac_do_roteador> -c <mac_do_cliente> <interface_monitor>

# Quebra offline da senha WPA/WPA2 a partir do handshake capturado, utilizando uma wordlist
aircrack-ng <captura.cap> -w <wordlist>
```

**Exemplo de uso:**

**Situação:** Observar as redes Wi-Fi ao redor com uma placa própria em modo monitor.

```bash
sudo airmon-ng start wlan0
sudo airodump-ng wlan0mon
```

**O que observar:** O nome, o canal, a força do sinal e o tipo de criptografia de cada rede; redes com WEP ou abertas merecem correção.

**Veja também:** [Kismet](#93-kismet) (alternativa: monitoramento passivo de vários protocolos) · [Hashcat](08-criptoanalise-senhas.md#81-hashcat) (complemento: avalia senhas WPA com GPU) · [Wireshark](10-engenharia-reversa-malware.md#103-wireshark) (complemento: mostra as capturas em detalhes)

## 9.2 Wifite <span class="tool-version">v3.0.0</span> { #92-wifite data-toc-label="9.2 Wifite" }

<span class="tool-tag">wi-fi</span> <span class="tool-tag">terminal</span> <span class="tool-tag">automação</span>

**Para que serve:** Automatizar a avaliação de redes Wi-Fi com outras ferramentas.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Automatizar auditorias de redes sem fio; escopo: orquestração de ferramentas *wireless* |
| Interface | Terminal |
| Licença | Livre (GPL-2.0) |
| Sistemas | Linux e Android (NetHunter) |
| No Kali | Já vem instalada (pacote `wifite`) |
| Site oficial | [github.com/kimocoder/wifite2](https://github.com/kimocoder/wifite2) |
| Documentação | [README do projeto](https://github.com/kimocoder/wifite2#readme) |

??? info "Como funciona"

    O Wifite é uma ferramenta de automação escrita em Python, que aciona outras ferramentas de redes sem fio (Aircrack-ng, Reaver, Hashcat, entre outras) a partir de uma única linha de comando.

    Em baixo nível, a ferramenta automatiza o que seria manual no Aircrack-ng: ativação do modo monitor, listagem das redes próximas por força de sinal, escolha dos testes aplicáveis a cada rede (como WPS, captura de *handshake* WPA ou WPA3 e WEP), desautenticação e envio do material capturado ao programa que avalia a senha.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Automação | Avaliar redes com menos trabalho manual. |
| Seleção de redes | Ver as redes por força de sinal e escolher quais avaliar. |
| Testes de WPS | Verificar falhas e PINs fracos no WPS. |
| Captura de *handshakes* | Obter o material usado para avaliar senhas WPA/WPA2. |
| Organização dos resultados | Guardar em arquivos as capturas e o que foi encontrado. |

**Escolha quando:** quiser automatizar a avaliação de redes Wi-Fi.

**Prefira outra quando:** quiser controlar cada ferramenta: use o [Aircrack-ng](#91-aircrack-ng).

**Atenção:** A automação ampla pode atingir redes fora do escopo; defina o alvo.

**Sintaxe e Comandos Principais:**

```bash
# Execução padrão, iniciando a varredura interativa de todas as redes próximas disponíveis
sudo wifite

# Execução direcionada a um alvo específico pelo BSSID, ignorando o menu de seleção interativo
sudo wifite -b <mac_do_roteador>

# Execução restrita aos testes de WPS (--wps apenas filtra a lista de redes)
sudo wifite --wps-only

# Execução não interativa: após o tempo de busca, em segundos, avalia todas as redes encontradas (só com todas no escopo)
sudo wifite -p <segundos> --kill
```

**Exemplo de uso:**

**Situação:** Avaliar apenas o seu próprio roteador de testes.

```bash
sudo wifite -b AA:BB:CC:DD:EE:FF
```

**O que observar:** Os testes executados e o resultado de cada um; se o WPS ou a senha forem fracos, o resultado mostra o que corrigir.

**Veja também:** [Kismet](#93-kismet) (alternativa: monitora redes sem interagir com elas) · [Hashcat](08-criptoanalise-senhas.md#81-hashcat) (complemento: avalia senhas WPA com GPU)

## 9.3 Kismet <span class="tool-version">2026-10-R1</span> { #93-kismet data-toc-label="9.3 Kismet" }

<span class="tool-tag">wi-fi</span> <span class="tool-tag">tráfego</span> <span class="tool-tag">interface-gráfica</span>

**Para que serve:** Detectar e monitorar, de forma passiva, redes Wi-Fi, Bluetooth e outros dispositivos sem fio.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Inventário e detecção de redes e dispositivos sem fio; escopo: *Sniffer* passivo multiprotocolo (Wi-Fi, Bluetooth, Zigbee, SDR) |
| Interface | Web |
| Licença | Livre (GPL-2.0) |
| Sistemas | Linux e macOS |
| No Kali | Já vem instalada (pacote `kismet`) |
| Site oficial | [kismetwireless.net](https://www.kismetwireless.net/) |
| Documentação | [kismetwireless.net/docs](https://www.kismetwireless.net/docs/) |

??? info "Como funciona"

    O Kismet é um *framework* de detecção, coleta e análise de redes sem fio, desenvolvido em C++, que opera como um *sniffer* passivo multiplataforma e multiprotocolo (802.11 Wi-Fi, Bluetooth Classic/BLE, Zigbee e sensores captados por Rádio Definido por Software - SDR).

    Diferente do Aircrack-ng, voltado à avaliação de chaves, o Kismet faz monitoramento contínuo e passivo: um único processo (`kismet`) gerencia várias fontes de captura (placas Wi-Fi, adaptadores Bluetooth, receptores SDR), grava os dados em um arquivo kismetdb (SQLite) e serve a interface web, que exibe os dados em tempo real e os alertas, como *rogue access points*, ataques de desautenticação em andamento e dispositivos realizando *fingerprinting* via *probe requests*.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Vários protocolos | Observar Wi-Fi, Bluetooth e Zigbee ao mesmo tempo, de forma passiva. |
| Alertas | Perceber pontos de acesso falsos, redes duplicadas e desautenticações. |
| Identificação de dispositivos | Reconhecer aparelhos pelo comportamento e por padrões de MAC. |
| Interface web | Ver dados, mapas e histórico no navegador. |
| Fontes de captura | Combinar placas Wi-Fi, adaptadores Bluetooth e receptores SDR, inclusive em outras máquinas. |

**Escolha quando:** quiser monitorar redes e dispositivos sem fio de forma passiva.

**Prefira outra quando:** precisar avaliar a senha de uma rede Wi-Fi: use o [Aircrack-ng](#91-aircrack-ng).

**Atenção:** Captura tráfego de terceiros dentro do alcance do rádio.

**Sintaxe e Comandos Principais:**

```bash
# Inicialização com a interface de captura (usuário no grupo kismet; o projeto recomenda não usar root)
kismet -c <interface_wifi>

# Inicialização com múltiplas fontes de captura simultâneas (ex: Wi-Fi e Bluetooth)
kismet -c <interface_wifi> -c <interface_bluetooth>

# Acesso à interface web de visualização e análise (padrão: porta 2501)
# Navegador: http://localhost:2501
# Consulta, pela API REST, aos dispositivos ativos no último minuto
curl -s http://localhost:2501/devices/last-time/-60/devices.json -u <usuario>:<senha>
```

**Exemplo de uso:**

**Situação:** Monitorar de forma passiva as redes sem fio do seu ambiente, com o usuário no grupo `kismet`.

```bash
kismet -c wlan0
```

**O que observar:** Em `http://localhost:2501`, a lista de redes e dispositivos e os alertas, como redes com o mesmo nome em equipamentos diferentes.

**Veja também:** [Wifite](#92-wifite) (alternativa: avaliação automatizada de redes Wi-Fi) · [Wireshark](10-engenharia-reversa-malware.md#103-wireshark) (complemento: mostra as capturas em detalhes) · [Netdiscover](02-enumeracao-mapeamento-rede.md#23-netdiscover) (complemento: lista dispositivos da rede local por ARP)
