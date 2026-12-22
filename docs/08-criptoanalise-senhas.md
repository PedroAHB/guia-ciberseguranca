---
description: "Ferramentas para avaliar a força de senhas a partir de hashes e gerar listas de palavras: para que servem e quando usar cada uma."
revisado: 2026-12-22
---

# 8. Criptoanálise e Quebra de Senhas

Reúne ferramentas que avaliam a força de senhas a partir de *hashes* e geram listas de palavras. São usadas em auditorias de política de senhas, recuperação autorizada e estudo. Hashcat aproveita a GPU, John the Ripper reconhece muitos formatos e arquivos protegidos, Crunch gera listas sob medida e CeWL monta listas com as palavras de um site.

!!! warning "Respeite o escopo e proteja credenciais"
    Trabalhe apenas com hashes e capturas obtidos de forma autorizada. Trate senhas recuperadas como dados sensíveis, limite sua exposição e elimine os artefatos conforme as regras do engajamento.

<!-- gerado: tabela -->

| Ferramenta | Para que serve | Destaca-se em | Interface | Licença | No Kali |
| --- | --- | --- | --- | --- | --- |
| [Hashcat](#81-hashcat) | Avaliar a força de senhas a partir de *hashes*, usando GPU. | Grandes volumes e algoritmos bem identificados; processamento: GPU; ponto forte: desempenho, máscaras e regras | Terminal | Livre (MIT) | Já vem instalada |
| [John the Ripper](#82-john-the-ripper) | Avaliar a força de senhas a partir de *hashes* e arquivos protegidos de muitos formatos. | Formatos variados e arquivos protegidos; processamento: CPU e OpenCL na edição Jumbo; ponto forte: detecção de formato e conversores `*2john` | Terminal | Livre (GPL-2.0 ou posterior) | Já vem instalada |
| [Crunch](#83-crunch) | Gerar listas de palavras com tamanho e caracteres definidos. | Padrões previsíveis e *wordlists* direcionadas; processamento: CPU/geração de arquivo; ponto forte: controle exato de comprimento e caracteres | Terminal | Livre (GPL-2.0) | Já vem instalada |
| [CeWL](#84-cewl) | Criar listas de palavras a partir do texto de um site. | Listas ligadas ao vocabulário de uma organização; processamento: leitura de páginas; ponto forte: palavras reais do próprio site | Terminal | Livre (CC BY-SA 2.0 ou GPL-3.0 ou posterior) | Já vem instalada |

<!-- /gerado -->

**Também úteis nesta categoria:** [Hydra](05-exploracao-servicos-bancos-dados.md#53-hydra), para avaliar senhas diretamente em serviços de rede.

## 8.1 Hashcat <span class="tool-version">v8.1.0</span> { #81-hashcat data-toc-label="8.1 Hashcat" }

<span class="tool-tag">senhas</span> <span class="tool-tag">terminal</span>

**Para que serve:** Avaliar a força de senhas a partir de *hashes*, usando GPU.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Grandes volumes e algoritmos bem identificados; processamento: GPU; ponto forte: desempenho, máscaras e regras |
| Interface | Terminal |
| Licença | Livre (MIT) |
| Sistemas | Linux, Windows e macOS |
| No Kali | Já vem instalada (pacote `hashcat`) |
| Site oficial | [hashcat.net/hashcat](https://hashcat.net/hashcat/) |
| Documentação | [hashcat.net/wiki](https://hashcat.net/wiki/) |

??? info "Como funciona"

    O Hashcat é um programa de recuperação de senhas desenvolvido em C, com *kernels* para CUDA, HIP, Metal e OpenCL, que usa Unidades de Processamento Gráfico (GPUs) e também CPUs. Em baixo nível, a ferramenta compila *kernels* específicos para cada algoritmo de *hash* suportado (mais de 780 modos, identificados numericamente) e distribui as tentativas entre os núcleos da GPU. A velocidade varia muito conforme o algoritmo e a placa.

    O motor oferece vários modos de ataque, escolhidos com a opção `-a`, como dicionário direto (*Straight*), combinação de duas listas (*Combination*), máscara (*Brute-Force*) e híbridos. Nos ataques com regras (*Rule-Based*), uma sintaxe compacta de transformação (ex: capitalização, substituição de caracteres, adição de sufixos numéricos) é aplicada sobre cada palavra de uma *wordlist*, o que amplia o espaço de busca sem armazenar essas variações.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Aceleração por GPU | Avaliar grandes volumes de *hashes* em menos tempo. |
| Muitos algoritmos | Trabalhar com mais de 780 tipos de *hash*, como NTLM, SHA, bcrypt e WPA. |
| Vários modos | Testar por dicionário, combinação, máscara ou regras. |
| Motor de regras | Variar palavras de uma lista sem criar novos arquivos. |
| Retomada e *benchmark* | Continuar sessões e medir o desempenho por algoritmo. |

**Escolha quando:** tiver grandes volumes de *hashes* e uma GPU disponível.

**Prefira outra quando:** precisar identificar formatos ou ler arquivos protegidos: use o [John the Ripper](#82-john-the-ripper).

**Sintaxe e Comandos Principais:**

```bash
# Ataque de dicionário simples especificando o modo do algoritmo de hash (ex: 1000 = NTLM)
hashcat -m <modo> -a 0 <arquivo_de_hashes> <wordlist>

# Ataque de dicionário combinado com um arquivo de regras de mutação (ex: best66.rule)
hashcat -m <modo> -a 0 <arquivo_de_hashes> <wordlist> -r <regras.rule>

# Ataque de força bruta baseado em máscara (ex: 8 caracteres, iniciando com letra maiúscula e terminando em 2 dígitos)
hashcat -m <modo> -a 3 <arquivo_de_hashes> ?u?l?l?l?l?l?d?d

# Exibição das senhas já quebradas em execuções anteriores, referenciando o arquivo de hashes original
hashcat -m <modo> <arquivo_de_hashes> --show
```

**Exemplo de uso:**

**Situação:** Avaliar a força de senhas de teste a partir de *hashes* NTLM que você criou.

```bash
hashcat -m 1000 -a 0 hashes_teste.txt senhas_teste.txt
```

**O que observar:** A velocidade, o progresso e, ao final, quantos *hashes* foram recuperados; senhas encontradas rapidamente são fracas.

**Veja também:** [Hydra](05-exploracao-servicos-bancos-dados.md#53-hydra) (alternativa: testa senhas em serviços de rede) · [Aircrack-ng](09-auditoria-redes-wireless.md#91-aircrack-ng) (alternativa: avalia senhas de redes Wi-Fi) · [Crunch](#83-crunch) (complemento: gera listas por tamanho e padrão)

## 8.2 John the Ripper <span class="tool-version">v1.9.0-Jumbo-1</span> { #82-john-the-ripper data-toc-label="8.2 John the Ripper" }

<span class="tool-tag">senhas</span> <span class="tool-tag">terminal</span>

**Para que serve:** Avaliar a força de senhas a partir de *hashes* e arquivos protegidos de muitos formatos.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Formatos variados e arquivos protegidos; processamento: CPU e OpenCL na edição Jumbo; ponto forte: detecção de formato e conversores `*2john` |
| Interface | Terminal |
| Licença | Livre (GPL-2.0 ou posterior) |
| Sistemas | Linux, outros Unix, macOS e Windows |
| No Kali | Já vem instalada (pacote `john`) |
| Site oficial | [openwall.com/john](https://www.openwall.com/john/) |
| Documentação | [openwall.com/john/doc](https://www.openwall.com/john/doc/) |

??? info "Como funciona"

    O John the Ripper (JtR) é um programa de teste de senhas desenvolvido em C. A variante *jumbo*, mantida pela comunidade, acrescenta centenas de tipos de *hash* e de cifras e o uso de GPU por OpenCL.

    Ele identifica automaticamente o tipo de muitos *hashes*, e os conversores da família *\*2john* extraem hashes de formatos de arquivo proprietários e complexos (ex: documentos protegidos do Office, arquivos ZIP/RAR criptografados, chaves privadas SSH) para o formato de texto simples que o motor de quebra consegue processar.

    O modo "Single Crack" usa os dados da própria conta (nome de usuário, campos GECOS e nome do diretório pessoal) como base para gerar candidatos, antes de recorrer a *wordlists*.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Identificação automática | Descobrir o formato do *hash* na maioria dos casos. |
| Conversores \*2john | Extrair *hashes* de arquivos protegidos, como Office, PDF, ZIP, RAR e chaves SSH. |
| Modo *Single* | Verificar senhas derivadas dos dados da própria conta. |
| Modo incremental | Testar combinações em ordem de probabilidade. |
| Arquivos *shadow* | Avaliar senhas de sistemas Unix com passwd e shadow. |

**Escolha quando:** tiver formatos variados ou arquivos protegidos por senha.

**Prefira outra quando:** tiver grandes volumes de *hashes* e uma GPU: use o [Hashcat](#81-hashcat).

**Sintaxe e Comandos Principais:**

```bash
# Conversão de um arquivo protegido (ex: chave privada SSH) para um formato de hash reconhecido pelo John
ssh2john <chave_privada> > <arquivo_de_hashes>

# Combinação dos arquivos passwd e shadow do Linux em um único arquivo processável
unshadow <arquivo_passwd> <arquivo_shadow> > <arquivo_de_hashes>

# Ataque de quebra utilizando o modo Single Crack (baseado nos metadados da própria conta)
john --single <arquivo_de_hashes>

# Ataque de dicionário padrão especificando a wordlist a ser utilizada
john --wordlist=<wordlist> <arquivo_de_hashes>

# Exibição das senhas já recuperadas em execuções anteriores
john --show <arquivo_de_hashes>
```

**Exemplo de uso:**

**Situação:** Avaliar senhas de contas de teste de uma máquina Linux sua.

```bash
unshadow passwd.txt shadow.txt > hashes_teste.txt
john --wordlist=senhas_teste.txt hashes_teste.txt
```

**O que observar:** O formato de *hash* identificado e as senhas encontradas, ao lado do nome da conta.

**Veja também:** [Hydra](05-exploracao-servicos-bancos-dados.md#53-hydra) (alternativa: testa senhas em serviços de rede) · [CeWL](#84-cewl) (complemento: cria listas com palavras de um site)

## 8.3 Crunch <span class="tool-version">v3.6</span> { #83-crunch data-toc-label="8.3 Crunch" }

<span class="tool-tag">senhas</span> <span class="tool-tag">terminal</span>

**Para que serve:** Gerar listas de palavras com tamanho e caracteres definidos.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Padrões previsíveis e *wordlists* direcionadas; processamento: CPU/geração de arquivo; ponto forte: controle exato de comprimento e caracteres |
| Interface | Terminal |
| Licença | Livre (GPL-2.0) |
| Sistemas | Linux (outros: não confirmado) |
| No Kali | Já vem instalada (pacote `crunch`) |
| Site oficial | [sourceforge.net/projects/crunch-wordlist](https://sourceforge.net/projects/crunch-wordlist/) |
| Documentação | [kali.org/tools/crunch](https://www.kali.org/tools/crunch/) |

!!! warning "Projeto sem atualizações recentes"
    A versão 3.6 do Crunch, a mais recente, é de 2014 (verificado em novembro de 2026). A ferramenta continua no conjunto padrão do Kali. Alternativas para gerar listas por padrão: `maskprocessor`, que também já vem no Kali, e as máscaras do [Hashcat](#81-hashcat).

??? info "Como funciona"

    O Crunch é um gerador de *wordlists* customizadas escrito em C, projetado para produzir combinações sistemáticas e exaustivas de caracteres de acordo com parâmetros rígidos definidos pelo operador (comprimento mínimo/máximo, conjunto de caracteres, padrões estruturais fixos). Diferente de *wordlists* estáticas pré-compiladas (como a rockyou.txt), que representam senhas reais previamente vazadas, o Crunch opera de forma puramente combinatória e determinística, iterando metodicamente por todo o espaço amostral definido pelos parâmetros de entrada.

    A opção de padrões (-t) fixa partes conhecidas da senha (ex: o nome da empresa) e varia apenas as posições restantes (ex: dígitos de ano ou caracteres especiais), o que reduz o espaço de busca em relação a uma força bruta genérica.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Geração por tamanho | Criar listas com comprimento mínimo e máximo definidos. |
| Conjuntos de caracteres | Escolher quais números, letras e símbolos entram. |
| Padrões fixos | Manter partes conhecidas e variar o restante. |
| Estimativa de tamanho | Saber o espaço e o total de combinações antes de gerar. |
| Saída direta | Gravar em arquivo ou enviar para outra ferramenta. |

**Escolha quando:** souber o tamanho, os caracteres ou o padrão da lista.

**Prefira outra quando:** quiser variar palavras de uma lista existente: use o [Hashcat](#81-hashcat).

**Sintaxe e Comandos Principais:**

```bash
# Geração de uma wordlist numérica pura (ex: todos os PINs de 4 dígitos), redirecionada para um arquivo
crunch 4 4 0123456789 -o <arquivo>

# Geração baseada em um padrão fixo, combinando um prefixo conhecido com sufixo numérico variável (@ = minúscula, % = número)
crunch 11 11 -t Empresa%%%% -o <arquivo>

# Geração com conjunto de caracteres customizado (letras minúsculas e dígitos), com saída direta via pipe para o Hashcat
crunch 6 8 abcdefghijklmnopqrstuvwxyz0123456789 | hashcat -m <modo> <arquivo_de_hashes>

# Estimativa do tamanho e da quantidade de linhas: aparece antes da geração, que pode ser interrompida com Ctrl+C
crunch 11 11 -t Empresa%%%%
```

**Exemplo de uso:**

**Situação:** Gerar uma lista pequena com um prefixo fixo e três dígitos.

```bash
crunch 10 10 -t Exemplo%%% -o lista_teste.txt
```

**O que observar:** O tamanho do arquivo e o total de 1.000 combinações, informados antes da geração, de `Exemplo000` a `Exemplo999`.

**Veja também:** [CeWL](#84-cewl) (alternativa: cria listas com palavras de um site) · [John the Ripper](#82-john-the-ripper) (complemento: avalia senhas com listas)

## 8.4 CeWL <span class="tool-version">v6.2.1</span> { #84-cewl data-toc-label="8.4 CeWL" }

<span class="tool-tag">senhas</span> <span class="tool-tag">web</span> <span class="tool-tag">terminal</span>

**Para que serve:** Criar listas de palavras a partir do texto de um site.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Listas ligadas ao vocabulário de uma organização; processamento: leitura de páginas; ponto forte: palavras reais do próprio site |
| Interface | Terminal |
| Licença | Livre (CC BY-SA 2.0 ou GPL-3.0 ou posterior) |
| Sistemas | Linux (outros: não confirmado) |
| No Kali | Já vem instalada (pacote `cewl`) |
| Site oficial | [digi.ninja/projects/cewl](https://digi.ninja/projects/cewl) |
| Documentação | [README do projeto](https://github.com/digininja/CeWL#readme) |

??? info "Como funciona"

    O CeWL é um programa em Ruby que percorre um site até uma profundidade definida, por padrão dois níveis, e reúne as palavras únicas encontradas. Por padrão, ele não sai do site informado.

    A lista resultante reflete o vocabulário da organização, como nomes de produtos e siglas, que costuma aparecer em senhas. Também é possível coletar endereços de e-mail e metadados de documentos.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Coleta de palavras | Montar uma lista com o vocabulário de um site. |
| Profundidade e limites | Escolher até onde percorrer e se outros sites podem ser visitados. |
| Filtros de palavras | Definir tamanho mínimo e máximo e aceitar números. |
| E-mails e metadados | Reunir endereços e autores citados em páginas e documentos. |
| Contagem e grupos | Ver as palavras mais frequentes e expressões com mais de uma palavra. |
| Autenticação e *proxy* | Ler sites com acesso restrito ou por meio de um *proxy*. |

**Escolha quando:** quiser saber se as senhas usam o vocabulário da própria organização.

**Prefira outra quando:** já souber o tamanho ou o padrão da lista: use o [Crunch](#83-crunch).

**Sintaxe e Comandos Principais:**

```bash
# Lista com a profundidade padrão
cewl -w <arquivo> https://site.example

# Palavras com pelo menos seis letras, até um nível
cewl -d 1 -m 6 -w <arquivo> https://site.example

# Palavras com números e contagem de cada uma
cewl --with-numbers -c https://site.example
```

**Exemplo de uso:**

**Situação:** Montar uma lista com as palavras de um site seu.

```bash
cewl -d 1 -m 6 -w lista_site.txt https://site.example
```

**O que observar:** O arquivo gerado, com uma palavra por linha; nomes de produtos e da organização que apareçam nele não devem fazer parte de senhas.

**Veja também:** [Hashcat](#81-hashcat) (alternativa: varia palavras de listas com regras) · [John the Ripper](#82-john-the-ripper) (complemento: avalia senhas com listas)
