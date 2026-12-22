---
description: "Ferramentas para validar falhas e avaliar senhas em serviços de rede, com autorização: para que servem e quando usar cada uma."
revisado: 2026-12-22
---

# 5. Validação de Falhas e Senhas em Serviços de Rede { #5-exploracao-de-servicos-e-bancos-de-dados }

Reúne ferramentas que verificam se falhas conhecidas e senhas fracas expõem serviços de rede. São usadas em auditorias autorizadas e em laboratórios de estudo. SearchSploit pesquisa *exploits* públicos, Metasploit valida vulnerabilidades, Hydra avalia senhas em muitos protocolos, NetExec se concentra em redes Windows e *Active Directory* e Impacket reúne *scripts* para os protocolos dessas redes.

<!-- gerado: tabela -->

| Ferramenta | Para que serve | Destaca-se em | Interface | Licença | No Kali |
| --- | --- | --- | --- | --- | --- |
| [Metasploit Framework](#51-metasploit-framework) | Verificar e validar vulnerabilidades conhecidas com uma grande biblioteca de módulos. | Validar vulnerabilidades conhecidas de forma controlada; escopo: exploração modular e pós-exploração | Terminal | Livre (BSD-3-Clause) | Já vem instalada |
| [SearchSploit](#52-searchsploit) | Pesquisar, sem internet, *exploits* e provas de conceito publicados no Exploit-DB. | Verificar se há *exploit* público para uma versão; escopo: consulta *offline* ao Exploit-DB | Terminal | Livre (GPL-2.0 ou posterior) | Já vem instalada |
| [Hydra](#53-hydra) | Testar a força de senhas em serviços de rede com autenticação, como SSH e FTP. | Testar senhas fracas em serviços expostos; escopo: autenticação *online* em serviços de rede | Terminal (gráfica com o xHydra) | Livre (AGPL-3.0) | Já vem instalada |
| [NetExec](#54-netexec-nxc) | Avaliar credenciais, permissões e configurações em redes Windows e *Active Directory*. | Validar credenciais e privilégios em escala; escopo: *Active Directory* via SMB, WinRM, LDAP, MSSQL e SSH | Terminal | Livre (BSD-2-Clause) | Já vem instalada |
| [Impacket](#55-impacket) | Usar e estudar protocolos de redes Windows, como SMB, LDAP e Kerberos, com *scripts* em Python. | Trabalhar diretamente com protocolos de rede; escopo: biblioteca em Python e *scripts* para SMB, MSRPC, LDAP, Kerberos e MSSQL | Terminal | Livre (Apache-1.1 modificada) | Já vem instalada |

<!-- /gerado -->

**Também úteis nesta categoria:** [SQLmap](04-seguranca-web-apis.md#43-sqlmap), para avaliar falhas de injeção que expõem bancos de dados.

## 5.1 Metasploit Framework <span class="tool-version">v6.5.15</span> { #51-metasploit-framework data-toc-label="5.1 Metasploit Framework" }

<span class="tool-tag">vulnerabilidades</span> <span class="tool-tag">rede</span> <span class="tool-tag">terminal</span>

**Para que serve:** Verificar e validar vulnerabilidades conhecidas com uma grande biblioteca de módulos.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Validar vulnerabilidades conhecidas de forma controlada; escopo: exploração modular e pós-exploração |
| Interface | Terminal |
| Licença | Livre (BSD-3-Clause) |
| Sistemas | Linux, Windows e macOS |
| No Kali | Já vem instalada (pacote `metasploit-framework`) |
| Site oficial | [metasploit.com](https://www.metasploit.com/) |
| Documentação | [docs.metasploit.com](https://docs.metasploit.com/) |

??? info "Como funciona"

    O Metasploit Framework, mantido pela Rapid7 e desenvolvido primariamente em Ruby, é uma plataforma modular que organiza *exploits*, *payloads* e utilitários em componentes reutilizáveis.

    Em baixo nível, sua arquitetura é dividida em módulos de *exploits* (código que abusa de uma vulnerabilidade específica), *payloads* (a carga útil executada após o sucesso, ex: *reverse shells*), *encoders* (ofuscação de *payloads* para evasão de antivírus/IDS) e *auxiliary* (varreduras e utilitários que não necessariamente concedem acesso).

    O componente central de pós-exploração, o Meterpreter, é um *payload* avançado que opera inteiramente em memória (*in-memory*, sem tocar o disco), comunicando-se com o atacante através de um canal criptografado e extensível dinamicamente via carregamento de novas funcionalidades (*stagers* e *stages*) sem a necessidade de reconexão.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Biblioteca de *exploits* | Confirmar se vulnerabilidades conhecidas afetam um sistema. |
| Geração de *payloads* | Preparar testes controlados para vários sistemas. |
| Meterpreter | Demonstrar, em ambiente autorizado, o impacto de um acesso. |
| Banco de dados | Relacionar *hosts*, serviços e credenciais encontrados. |
| Módulos auxiliares | Fazer varreduras e verificações sem usar um *exploit*. |

**Escolha quando:** quiser validar vulnerabilidades em laboratório com uma grande biblioteca.

**Prefira outra quando:** só quiser saber se existe *exploit* público: use o [SearchSploit](#52-searchsploit).

**Atenção:** *Exploits* podem afetar a disponibilidade; use apenas no escopo autorizado.

**Sintaxe e Comandos Principais:**

```bash
# Inicialização da console interativa principal (o banco de dados é opcional; -n inicia sem ele)
msfconsole
```

```text title="Console do msfconsole"
# Dentro da console: busca, seleção e configuração de um módulo de exploit
search <termo>
use <exploit>
show options
set RHOSTS <alvo>
set LHOST <seu_ip>
set PAYLOAD <payload>
exploit
```

```bash
# Geração de um payload standalone (reverse shell) via msfvenom para entrega manual
msfvenom -p <payload> LHOST=<seu_ip> LPORT=<porta> -f <formato> -o <arquivo>
```

**Exemplo de uso:**

**Situação:** Pesquisar um módulo e ver suas opções, sem executá-lo.

```text title="Console do msfconsole"
search ms17_010
use exploit/windows/smb/ms17_010_eternalblue
show options
```

**O que observar:** A lista de módulos encontrados, com tipo e data, e depois as opções obrigatórias do módulo escolhido.

**Veja também:** [Nuclei](03-analise-vulnerabilidades.md#31-nuclei) (alternativa: verifica falhas conhecidas com modelos) · [Nmap](02-enumeracao-mapeamento-rede.md#21-nmap-network-mapper) (complemento: mostra serviços e versões)

## 5.2 SearchSploit <span class="tool-version">exploitdb 2026-12-21</span> { #52-searchsploit data-toc-label="5.2 SearchSploit" }

<span class="tool-tag">vulnerabilidades</span> <span class="tool-tag">terminal</span>

**Para que serve:** Pesquisar, sem internet, *exploits* e provas de conceito publicados no Exploit-DB.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Verificar se há *exploit* público para uma versão; escopo: consulta *offline* ao Exploit-DB |
| Interface | Terminal |
| Licença | Livre (GPL-2.0 ou posterior) |
| Sistemas | Linux, Windows e macOS |
| No Kali | Já vem instalada (pacote `exploitdb`) |
| Site oficial | [gitlab.com/exploit-database/exploitdb](https://gitlab.com/exploit-database/exploitdb) |
| Documentação | [exploit-db.com/searchsploit](https://www.exploit-db.com/searchsploit) |

??? info "Como funciona"

    O SearchSploit é a ferramenta de linha de comando oficial para consulta *offline* ao *Exploit Database* (Exploit-DB), escrita em Bash e mantida pela Offensive Security. Em baixo nível, ela opera sobre uma cópia local espelhada (via Git) de todo o repositório de *exploits*, *shellcodes* e artigos técnicos do Exploit-DB, eliminando a dependência de conectividade com a internet durante engajamentos em redes segmentadas ou *air-gapped*.

    As consultas são processadas através de um índice de metadados estruturado em CSV (files_exploits.csv), permitindo buscas rápidas por título, plataforma, tipo de vulnerabilidade ou identificador CVE, retornando o caminho exato do código-fonte do *exploit* correspondente no sistema de arquivos local para inspeção ou execução imediata.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Consulta *offline* | Pesquisar no Exploit-DB sem enviar buscas pela internet. |
| Filtros | Encontrar registros por título, CVE, plataforma ou tipo. |
| Cópia do código | Ler e estudar a prova de conceito no diretório atual. |
| Correlação com o Nmap | Relacionar versões encontradas a registros públicos. |

**Escolha quando:** quiser saber se existe *exploit* público para uma versão.

**Prefira outra quando:** quiser validar a falha com módulos prontos: use o [Metasploit Framework](#51-metasploit-framework).

**Atenção:** Revise o código público antes de qualquer execução.

**Sintaxe e Comandos Principais:**

```bash
# Busca textual simples por um serviço, produto ou versão específica
searchsploit <termo>

# Busca restrita a um identificador CVE específico
searchsploit --cve <cve>

# Exibição do código-fonte completo do exploit diretamente no terminal
searchsploit -x <edb_id>

# Cópia do exploit e de seus arquivos associados (mirror) para o diretório atual
searchsploit -m <edb_id>
```

**Exemplo de uso:**

**Situação:** Verificar se uma versão usada no seu laboratório tem *exploit* público.

```bash
searchsploit proftpd 1.3.5
```

**O que observar:** O título e o caminho local de cada registro; a existência de um *exploit* indica que a versão deve ser atualizada.

**Veja também:** [Nuclei](03-analise-vulnerabilidades.md#31-nuclei) (alternativa: verifica CVEs no próprio sistema) · [Nmap](02-enumeracao-mapeamento-rede.md#21-nmap-network-mapper) (complemento: identifica versões de serviços)

## 5.3 Hydra <span class="tool-version">v9.9</span> { #53-hydra data-toc-label="5.3 Hydra" }

<span class="tool-tag">senhas</span> <span class="tool-tag">rede</span> <span class="tool-tag">terminal</span>

**Para que serve:** Testar a força de senhas em serviços de rede com autenticação, como SSH e FTP.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Testar senhas fracas em serviços expostos; escopo: autenticação *online* em serviços de rede |
| Interface | Terminal (gráfica com o xHydra) |
| Licença | Livre (AGPL-3.0) |
| Sistemas | Linux, macOS, BSD, Solaris e Windows (Cygwin) |
| No Kali | Já vem instalada (pacote `hydra`) |
| Site oficial | [github.com/vanhauser-thc/thc-hydra](https://github.com/vanhauser-thc/thc-hydra) |
| Documentação | [README do projeto](https://github.com/vanhauser-thc/thc-hydra#readme) |

??? info "Como funciona"

    O Hydra (THC-Hydra) é uma ferramenta de ataque de força bruta e dicionário *online*, escrita em C, projetada para testar credenciais de autenticação em dezenas de protocolos e serviços de rede.

    Em baixo nível, sua arquitetura é fundamentada em *módulos de protocolo* independentes e em processos paralelos (criados com fork), que estabelecem múltiplas conexões TCP/UDP simultâneas com o serviço, enviam combinações de usuário/senha e analisam o código de retorno ou a mensagem de resposta do *daemon* (ex: "530 Login incorrect" via FTP, ou o código de status HTTP de um formulário web) para inferir o sucesso ou falha da tentativa.

    Diferente de ataques *offline* contra hashes, o Hydra interage diretamente com o serviço em produção, tornando-o suscetível a mecanismos de defesa como *rate limiting*, *account lockout* e detecção por IDS/IPS.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Muitos protocolos | Avaliar senhas em mais de 50 protocolos, como SSH, FTP e RDP. |
| Execução paralela | Ajustar quantas tentativas ocorrem ao mesmo tempo. |
| Listas combinadas | Testar pares de usuário e senha ou padrões de caracteres. |
| Formulários web | Avaliar páginas de *login*, reconhecendo mensagens de falha. |
| Retomada e ritmo | Continuar testes interrompidos e controlar o intervalo entre tentativas. |

**Escolha quando:** quiser avaliar senhas em serviços de rede variados.

**Prefira outra quando:** o ambiente for Windows ou *Active Directory*: use o [NetExec](#54-netexec-nxc).

**Atenção:** Sujeito a *rate limiting*, bloqueio de contas e detecção por IDS/IPS.

**Sintaxe e Comandos Principais:**

```bash
# Ataque de dicionário contra um serviço SSH utilizando um usuário fixo e uma wordlist de senhas
hydra -l <usuario> -P <wordlist> <alvo> ssh

# Ataque combinando listas de usuários e senhas contra um serviço FTP, com paralelismo elevado
hydra -L <lista_de_usuarios> -P <wordlist> -t 64 <alvo> ftp

# Ataque de força bruta contra um formulário de login web (HTTP POST), identificando a string de falha
hydra -l <usuario> -P <wordlist> <alvo> http-post-form "/login:usuario=^USER^&senha=^PASS^:F=Login invalido"
```

**Exemplo de uso:**

**Situação:** Avaliar a senha de uma conta de teste em um servidor SSH do seu laboratório.

```bash
hydra -l aluno -P senhas_teste.txt -t 4 -f 192.168.56.30 ssh
```

**O que observar:** Se a senha estiver na lista, o par encontrado aparece em destaque e a execução para; no servidor, confira os registros das tentativas.

**Veja também:** [John the Ripper](08-criptoanalise-senhas.md#82-john-the-ripper) (alternativa: avalia senhas a partir de *hashes*) · [CeWL](08-criptoanalise-senhas.md#84-cewl) (complemento: cria listas com palavras de um site) · [Crunch](08-criptoanalise-senhas.md#83-crunch) (complemento: gera listas por tamanho e padrão)

## 5.4 NetExec (NXC) <span class="tool-version">v1.5.1</span> { #54-netexec-nxc data-toc-label="5.4 NetExec" }

<span class="tool-tag">active-directory</span> <span class="tool-tag">rede</span> <span class="tool-tag">senhas</span> <span class="tool-tag">terminal</span>

**Para que serve:** Avaliar credenciais, permissões e configurações em redes Windows e *Active Directory*.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Validar credenciais e privilégios em escala; escopo: *Active Directory* via SMB, WinRM, LDAP, MSSQL e SSH |
| Interface | Terminal |
| Licença | Livre (BSD-2-Clause) |
| Sistemas | Linux, Windows e macOS |
| No Kali | Já vem instalada (pacote `netexec`) |
| Site oficial | [github.com/Pennyw0rth/NetExec](https://github.com/Pennyw0rth/NetExec) |
| Documentação | [netexec.wiki](https://www.netexec.wiki/) |

??? info "Como funciona"

    O NetExec, sucessor direto e mantido ativamente do descontinuado CrackMapExec (CME), é um *framework* de exploração e enumeração pós-comprometimento para ambientes *Active Directory*, desenvolvido em Python. Sua arquitetura é centrada na automação de tarefas administrativas em escala através dos protocolos SMB, WinRM, MSSQL, SSH e LDAP.

    Em baixo nível, a ferramenta implementa os protocolos de autenticação NTLM e Kerberos de forma nativa (sem depender de binários do sistema como o *smbclient*), permitindo validar credenciais (senhas em texto claro, hashes NTLM ou tíquetes Kerberos) em vários *hosts* ao mesmo tempo.

    Sua extensibilidade modular embute funcionalidades avançadas de pós-exploração, como a extração remota do banco SAM/LSA, execução de comandos via WMI/SMBExec e coleta de dados para posterior análise de caminhos de ataque no BloodHound.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Validação de credenciais | Saber em quais máquinas uma credencial é aceita, por SMB, WinRM, LDAP, MSSQL e SSH. |
| Autenticação por *hash* ou tíquete | Avaliar a exposição de NTLM e Kerberos sem a senha em texto. |
| Execução remota | Demonstrar o que um acesso permitiria em cada máquina. |
| Leitura de credenciais locais | Verificar quais *hashes* ficam expostos em SAM e LSA. |
| Módulos | Acrescentar tarefas, como coleta para o BloodHound ou busca em compartilhamentos. |

**Escolha quando:** quiser avaliar credenciais e permissões em muitas máquinas Windows.

**Prefira outra quando:** precisar testar senhas em protocolos variados: use o [Hydra](#53-hydra).

**Atenção:** Tentativas em massa podem bloquear contas e gerar alertas.

**Sintaxe e Comandos Principais:**

```bash
# Validação de uma única credencial contra um bloco de rede via SMB, identificando hosts com admin local
nxc smb <rede> -u <usuario> -p <senha>

# Ataque de password spraying com uma lista de usuários contra uma única senha, sinalizando sucesso de admin
nxc smb <rede> -u <lista_de_usuarios> -p <senha> --continue-on-success

# Execução remota de um comando em hosts autenticados com sucesso via SMB
nxc smb <alvo> -u <usuario> -p <senha> -x <comando>

# Extração remota do banco de credenciais SAM utilizando hash NTLM (pass-the-hash) em vez da senha
nxc smb <alvo> -u <usuario> -H <hash_ntlm> --sam
```

**Exemplo de uso:**

**Situação:** Ver em quais máquinas Windows do seu laboratório uma conta de teste é aceita.

```bash
nxc smb 192.168.56.0/24 -u aluno -p 'SenhaDeTeste' --continue-on-success
```

**O que observar:** Uma linha por máquina, com nome e versão do sistema; `[+]` indica que a conta foi aceita e `[-]`, que foi recusada.

**Veja também:** [Evil-WinRM](07-movimentacao-lateral-persistencia.md#73-evil-winrm) (alternativa: terminal remoto em uma máquina Windows) · [BloodHound](06-pos-exploracao-escalonamento.md#63-bloodhound) (complemento: mostra relações do *Active Directory* em grafo) · [Proxychains-ng](07-movimentacao-lateral-persistencia.md#72-proxychains) (complemento: permite o uso por um *proxy*)

## 5.5 Impacket <span class="tool-version">v0.13.1</span> { #55-impacket data-toc-label="5.5 Impacket" }

<span class="tool-tag">active-directory</span> <span class="tool-tag">windows</span> <span class="tool-tag">rede</span> <span class="tool-tag">terminal</span>

**Para que serve:** Usar e estudar protocolos de redes Windows, como SMB, LDAP e Kerberos, com *scripts* em Python.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Trabalhar diretamente com protocolos de rede; escopo: biblioteca em Python e *scripts* para SMB, MSRPC, LDAP, Kerberos e MSSQL |
| Interface | Terminal |
| Licença | Livre (Apache-1.1 modificada) |
| Sistemas | Linux (outros: não confirmado) |
| No Kali | Já vem instalada (pacote `impacket-scripts`) |
| Site oficial | [github.com/fortra/impacket](https://github.com/fortra/impacket) |
| Documentação | [README do projeto](https://github.com/fortra/impacket#readme) |

??? info "Como funciona"

    O Impacket é uma coleção de classes em Python para trabalhar com protocolos de rede, com foco em acesso de baixo nível aos pacotes e, em protocolos como SMB e MSRPC, na implementação do próprio protocolo. Aceita autenticação com senha, *hash*, tíquete ou chave, por NTLM e Kerberos.

    Os exemplos que acompanham a biblioteca viraram ferramentas por si só. No Kali, o pacote `impacket-scripts` os oferece como comandos com o prefixo `impacket-`, como `impacket-smbclient`.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Cliente SMB | Navegar em compartilhamentos de arquivos. |
| Consultas ao *Active Directory* | Ver usuários, computadores e delegações de um domínio. |
| Cliente MSSQL | Conectar a bancos Microsoft SQL Server. |
| Várias autenticações | Avaliar o acesso com senha, *hash* ou tíquete Kerberos. |
| Biblioteca em Python | Criar ferramentas próprias sobre os mesmos protocolos. |

**Escolha quando:** quiser consultar um protocolo de rede Windows ou criar ferramentas próprias.

**Prefira outra quando:** precisar verificar muitas máquinas de uma vez: use o [NetExec](#54-netexec-nxc).

**Atenção:** Alguns *scripts* alteram sistemas ou expõem credenciais; use apenas com autorização.

**Sintaxe e Comandos Principais:**

```bash
# Compartilhamentos SMB, em modo interativo
impacket-smbclient <dominio>/<usuario>@<alvo>

# Usuários de um domínio
impacket-GetADUsers -all -dc-ip <controlador_de_dominio> <dominio>/<usuario>

# Delegações configuradas no domínio
impacket-findDelegation -dc-ip <controlador_de_dominio> <dominio>/<usuario>

# Banco Microsoft SQL Server, com autenticação do Windows
impacket-mssqlclient -windows-auth <dominio>/<usuario>@<alvo>
```

**Exemplo de uso:**

**Situação:** Listar os usuários de um domínio do seu laboratório com uma conta de teste.

```bash
impacket-GetADUsers -all -dc-ip 192.168.56.10 lab.example/aluno
```

**O que observar:** Depois de pedir a senha, o comando mostra uma tabela com nome, e-mail, última troca de senha e último acesso; contas sem uso merecem revisão.

**Veja também:** [Evil-WinRM](07-movimentacao-lateral-persistencia.md#73-evil-winrm) (alternativa: terminal remoto em uma máquina Windows) · [BloodHound](06-pos-exploracao-escalonamento.md#63-bloodhound) (complemento: mostra relações do *Active Directory* em grafo) · [Wireshark](10-engenharia-reversa-malware.md#103-wireshark) (complemento: mostra os pacotes desses protocolos)
