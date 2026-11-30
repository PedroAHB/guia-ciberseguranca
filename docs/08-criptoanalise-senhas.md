---
description: "Ferramentas para avaliar a força de senhas a partir de hashes e gerar listas de palavras: para que servem e quando usar cada uma."
---

# 8. Criptoanálise e Quebra de Senhas

Reúne ferramentas que avaliam a força de senhas a partir de *hashes* e geram listas de palavras. São usadas em auditorias de política de senhas, recuperação autorizada e estudo. Hashcat aproveita a GPU, John the Ripper reconhece muitos formatos e arquivos protegidos, Crunch gera listas sob medida e CeWL monta listas com as palavras de um site.

!!! warning "Respeite o escopo e proteja credenciais"
    Trabalhe apenas com hashes e capturas obtidos de forma autorizada. Trate senhas recuperadas como dados sensíveis, limite sua exposição e elimine os artefatos conforme as regras do engajamento.

| Ferramenta | Para que serve | Destaca-se em | Interface | Licença | No Kali |
| --- | --- | --- | --- | --- | --- |
| [Hashcat](#81-hashcat) | Avaliar a força de senhas a partir de *hashes*, usando GPU. | Grandes volumes e algoritmos bem identificados; processamento: GPU; ponto forte: desempenho, máscaras e regras | Terminal | Livre (MIT) | Já vem instalada |
| [John the Ripper](#82-john-the-ripper) | Avaliar a força de senhas a partir de *hashes* e arquivos protegidos de muitos formatos. | Formatos variados e arquivos protegidos; processamento: CPU e OpenCL na edição Jumbo; ponto forte: detecção de formato e conversores `*2john` | Terminal | Livre (GPL-2.0 ou posterior) | Já vem instalada |
| [Crunch](#83-crunch) | Gerar listas de palavras com tamanho e caracteres definidos. | Padrões previsíveis e *wordlists* direcionadas; processamento: CPU/geração de arquivo; ponto forte: controle exato de comprimento e caracteres | Terminal | Livre (GPL-2.0) | Já vem instalada |
| [CeWL](#84-cewl) | Criar listas de palavras a partir do texto de um site. | Listas ligadas ao vocabulário de uma organização; processamento: leitura de páginas; ponto forte: palavras reais do próprio site | Terminal | Livre (CC BY-SA 2.0 ou GPL-3.0 ou posterior) | Já vem instalada |

**Também úteis nesta categoria:** [Hydra](05-exploracao-servicos-bancos-dados.md#53-hydra), para avaliar senhas diretamente em serviços de rede.

## 8.1 Hashcat — v7.1.2 { #81-hashcat }

<span class="tool-tag">senhas</span> <span class="tool-tag">terminal</span>

**Para que serve:** Avaliar a força de senhas a partir de *hashes*, usando GPU.

| Ficha rápida | |
| --- | --- |
| Interface | Terminal |
| Licença | Livre (MIT) |
| Sistemas | Linux, Windows e macOS |
| No Kali | Já vem instalada (pacote `hashcat`) |
| Site oficial | [hashcat.net/hashcat](https://hashcat.net/hashcat/) |
| Documentação | [hashcat.net/wiki](https://hashcat.net/wiki/) |

??? info "Como funciona"

    O Hashcat é o motor de quebra de senhas mais performático da indústria, desenvolvido em C e OpenCL/CUDA, arquitetado para explorar o paralelismo massivo de Unidades de Processamento Gráfico (GPUs) em vez de depender exclusivamente do processamento sequencial de CPUs. Em baixo nível, a ferramenta compila *kernels* de computação específicos para cada algoritmo de *hash* suportado (mais de 350 modos, identificados numericamente), distribuindo o cálculo de milhões a bilhões de tentativas de *hash* por segundo entre os múltiplos núcleos de processamento paralelo de uma GPU.

    O motor suporta múltiplos vetores de ataque simultâneos e mutuamente combináveis — força bruta pura (*Brute-Force*), dicionário direto (*Straight*), *combinator* (concatenação de duas listas) e, mais notavelmente, ataques baseados em regras (*Rule-Based*), onde uma sintaxe compacta de transformação (ex: capitalização, substituição de caracteres, adição de sufixos numéricos) é aplicada dinamicamente sobre cada palavra de uma *wordlist* de entrada, multiplicando exponencialmente o espaço de busca sem a necessidade de armazenar fisicamente essas variações.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Aceleração por GPU | Avaliar grandes volumes de *hashes* em menos tempo. |
| Muitos algoritmos | Trabalhar com mais de 350 tipos de *hash*, como NTLM, SHA, bcrypt e WPA. |
| Modos combináveis | Testar por dicionário, combinação, máscara ou regras. |
| Motor de regras | Variar palavras de uma lista sem criar novos arquivos. |
| Retomada e *benchmark* | Continuar sessões e medir o desempenho por algoritmo. |

**Escolha quando:** tiver grandes volumes de *hashes* e uma GPU disponível.

**Prefira outra quando:** precisar identificar formatos ou ler arquivos protegidos: use o [John the Ripper](#82-john-the-ripper).

**Sintaxe e Comandos Principais:**

```bash
# Ataque de dicionário simples especificando o modo do algoritmo de hash (ex: 1000 = NTLM)
hashcat -m [modo_hash] -a 0 [arquivo_hashes.txt] [wordlist.txt]

# Ataque de dicionário combinado com um arquivo de regras de mutação (ex: best64.rule)
hashcat -m [modo_hash] -a 0 [arquivo_hashes.txt] [wordlist.txt] -r [regras.rule]

# Ataque de força bruta baseado em máscara (ex: 8 caracteres, iniciando com letra maiúscula e terminando em 2 dígitos)
hashcat -m [modo_hash] -a 3 [arquivo_hashes.txt] ?u?l?l?l?l?l?d?d

# Exibição das senhas já quebradas em execuções anteriores, referenciando o arquivo de hashes original
hashcat -m [modo_hash] [arquivo_hashes.txt] --show
```

**Exemplo de uso:**

**Situação:** Avaliar a força de senhas de teste a partir de *hashes* NTLM que você criou.

```bash
hashcat -m 1000 -a 0 hashes_teste.txt senhas_teste.txt
```

**O que observar:** A velocidade, o progresso e, ao final, quantos *hashes* foram recuperados; senhas encontradas rapidamente são fracas.

## 8.2 John the Ripper — v1.9.0-Jumbo-1 { #82-john-the-ripper }

<span class="tool-tag">senhas</span> <span class="tool-tag">terminal</span>

**Para que serve:** Avaliar a força de senhas a partir de *hashes* e arquivos protegidos de muitos formatos.

| Ficha rápida | |
| --- | --- |
| Interface | Terminal |
| Licença | Livre (GPL-2.0 ou posterior) |
| Sistemas | Linux, outros Unix, macOS e Windows |
| No Kali | Já vem instalada (pacote `john`) |
| Site oficial | [openwall.com/john](https://www.openwall.com/john/) |
| Documentação | [openwall.com/john/doc](https://www.openwall.com/john/doc/) |

??? info "Como funciona"

    O John the Ripper (JtR) é um dos motores de quebra de senhas mais tradicionais e versáteis da indústria, desenvolvido em C, historicamente otimizado para processamento em CPU (embora sua variante *jumbo* também ofereça suporte experimental a OpenCL).

    Sua distinção arquitetural central reside no utilitário auxiliar *format-agnostic*, capaz de identificar automaticamente o algoritmo de um *hash* através de análise estrutural (comprimento, *salt*, delimitadores), e no script auxiliar *\*2john*, uma família de conversores que extrai hashes de formatos de arquivo proprietários e complexos (ex: documentos protegidos do Office, arquivos ZIP/RAR criptografados, chaves privadas SSH) para o formato de texto simples que o motor de quebra consegue processar.

    O modo de ataque "Single Crack" é particularmente notável por sua inteligência contextual, utilizando os próprios metadados da conta (nome de usuário, campos GECOS) como base para gerar candidatos de senha altamente direcionados antes de recorrer a *wordlists* genéricas.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Identificação automática | Descobrir o formato do *hash* na maioria dos casos. |
| Conversores \*2john | Extrair *hashes* de arquivos protegidos, como Office, PDF, ZIP, RAR e chaves SSH. |
| Modo *Single* | Verificar senhas derivadas dos dados da própria conta. |
| Modo incremental | Testar combinações em ordem de probabilidade. |
| Arquivos *shadow* | Avaliar senhas de sistemas Unix com passwd e shadow. |

**Escolha quando:** tiver formatos variados ou arquivos protegidos por senha.

**Prefira outra quando:** tiver grandes volumes de *hashes* e uma GPU: use o [hashcat](#81-hashcat).

**Sintaxe e Comandos Principais:**

```bash
# Conversão de um arquivo protegido (ex: chave privada SSH) para um formato de hash reconhecido pelo John
ssh2john [chave_privada_id_rsa] > [hash_extraido.txt]

# Combinação dos arquivos passwd e shadow do Linux em um único arquivo processável
unshadow [arquivo_passwd] [arquivo_shadow] > [hashes_combinados.txt]

# Ataque de quebra utilizando o modo Single Crack (baseado nos metadados da própria conta)
john --single [arquivo_de_hashes.txt]

# Ataque de dicionário padrão especificando a wordlist a ser utilizada
john --wordlist=[wordlist.txt] [arquivo_de_hashes.txt]

# Exibição das senhas já recuperadas em execuções anteriores
john --show [arquivo_de_hashes.txt]
```

**Exemplo de uso:**

**Situação:** Avaliar senhas de contas de teste de uma máquina Linux sua.

```bash
unshadow passwd.txt shadow.txt > hashes_teste.txt
john --wordlist=senhas_teste.txt hashes_teste.txt
```

**O que observar:** O formato de *hash* identificado e as senhas encontradas, ao lado do nome da conta.

## 8.3 Crunch — v3.6 { #83-crunch }

<span class="tool-tag">senhas</span> <span class="tool-tag">terminal</span>

**Para que serve:** Gerar listas de palavras com tamanho e caracteres definidos.

| Ficha rápida | |
| --- | --- |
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

    Sua funcionalidade de padrões (-t) é particularmente relevante para engenharia social direcionada, permitindo fixar segmentos conhecidos ou inferidos da senha (ex: o nome da empresa) e permutar apenas as posições variáveis remanescentes (ex: dígitos de ano ou caracteres especiais), reduzindo drasticamente o espaço de busca em relação a uma força bruta genérica e irrestrita.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Geração por tamanho | Criar listas com comprimento mínimo e máximo definidos. |
| Conjuntos de caracteres | Escolher quais números, letras e símbolos entram. |
| Padrões fixos | Manter partes conhecidas e variar o restante. |
| Estimativa de tamanho | Saber o espaço e o total de combinações antes de gerar. |
| Saída direta | Gravar em arquivo ou enviar para outra ferramenta. |

**Escolha quando:** souber o tamanho, os caracteres ou o padrão da lista.

**Prefira outra quando:** quiser variar palavras de uma lista existente: use o [hashcat](#81-hashcat).

**Sintaxe e Comandos Principais:**

```bash
# Geração de uma wordlist numérica pura (ex: todos os PINs de 4 dígitos), redirecionada para um arquivo
crunch 4 4 0123456789 -o [pins_4digitos.txt]

# Geração baseada em um padrão fixo, combinando um prefixo conhecido com sufixo numérico variável (@ = minúscula, % = número)
crunch 8 8 -t Empresa%%%% -o [wordlist_direcionada.txt]

# Geração com conjunto de caracteres customizado (letras minúsculas e dígitos), com saída direta via pipe para o Hashcat
crunch 6 8 abcdefghijklmnopqrstuvwxyz0123456789 | hashcat -m [modo_hash] [arquivo_hashes.txt]

# Estimativa do tamanho e quantidade de linhas resultantes sem gerar o arquivo completo
crunch 8 8 -t Empresa%%%% --stats
```

**Exemplo de uso:**

**Situação:** Gerar uma lista pequena com um prefixo fixo e três dígitos.

```bash
crunch 10 10 -t Exemplo%%% -o lista_teste.txt
```

**O que observar:** O tamanho do arquivo e o total de 1.000 combinações, informados antes da geração, de `Exemplo000` a `Exemplo999`.

## 8.4 CeWL — v6.2.1 { #84-cewl }

<span class="tool-tag">senhas</span> <span class="tool-tag">web</span> <span class="tool-tag">terminal</span>

**Para que serve:** Criar listas de palavras a partir do texto de um site.

| Ficha rápida | |
| --- | --- |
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
cewl -w [lista.txt] [https://site.example]

# Palavras com pelo menos seis letras, até um nível
cewl -d 1 -m 6 -w [lista.txt] [https://site.example]

# Palavras com números e contagem de cada uma
cewl --with-numbers -c [https://site.example]
```

**Exemplo de uso:**

**Situação:** Montar uma lista com as palavras de um site seu.

```bash
cewl -d 1 -m 6 -w lista_site.txt https://site.example
```

**O que observar:** O arquivo gerado, com uma palavra por linha; nomes de produtos e da organização que apareçam nele não devem fazer parte de senhas.
