---
description: "Ferramentas para encontrar problemas de segurança em código, contêineres e infraestrutura: para que servem e quando usar cada uma."
revisado: 2026-12-22
---

# 11. DevSecOps e Automação de Segurança

Reúne ferramentas que encontram problemas de segurança em código, contêineres e infraestrutura antes da publicação. São usadas por equipes de desenvolvimento e operação, no terminal ou em *pipelines* de CI/CD. Trivy analisa imagens, dependências e configurações, Checkov se concentra em infraestrutura como código, Semgrep analisa o código-fonte e Gitleaks procura segredos no histórico do Git.

!!! tip "Use códigos de saída como *quality gates*"
    Configure as ferramentas para retornar um código diferente de zero quando os critérios de risco forem violados. Dessa forma, o próprio sistema de CI bloqueia a promoção do artefato sem depender de análise manual.

<!-- gerado: tabela -->

| Ferramenta | Para que serve | Destaca-se em | Interface | Licença | No Kali |
| --- | --- | --- | --- | --- | --- |
| [Trivy](#111-trivy) | Encontrar vulnerabilidades, segredos e erros de configuração em contêineres, código e infraestrutura. | Uma só ferramenta para imagens, dependências, segredos e configurações | Terminal | Livre (Apache-2.0) | [Instalação avulsa](#111-trivy) |
| [Checkov](#112-checkov) | Verificar erros de segurança em infraestrutura como código, como Terraform e Kubernetes. | Infraestrutura como código, com políticas próprias e conformidade | Terminal | Livre (Apache-2.0) | [Instalação avulsa](#112-checkov) |
| [Semgrep](#113-semgrep) | Encontrar falhas e padrões inseguros em código-fonte. | Código da própria aplicação, com regras fáceis de ler e de criar | Terminal | Livre (LGPL-2.1, edição Community) | [Instalação avulsa](#113-semgrep) |
| [Gitleaks](#114-gitleaks) | Encontrar senhas, chaves e *tokens* esquecidos em repositórios Git e em arquivos. | Segredos no histórico do Git, mesmo os já apagados dos arquivos | Terminal | Livre (MIT) | [Instalação avulsa](#114-gitleaks) |

<!-- /gerado -->

## 11.1 Trivy <span class="tool-version">v0.77.0</span> { #111-trivy data-toc-label="11.1 Trivy" }

<span class="tool-tag">contêineres</span> <span class="tool-tag">vulnerabilidades</span> <span class="tool-tag">terminal</span> <span class="tool-tag">automação</span>

**Para que serve:** Encontrar vulnerabilidades, segredos e erros de configuração em contêineres, código e infraestrutura.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Uma só ferramenta para imagens, dependências, segredos e configurações |
| Interface | Terminal |
| Licença | Livre (Apache-2.0) |
| Sistemas | Linux, Windows, macOS e FreeBSD |
| No Kali | Instalação avulsa (pacote `trivy`) |
| Site oficial | [trivy.dev](https://trivy.dev/) |
| Documentação | [trivy.dev/docs](https://trivy.dev/docs/latest/guide/) |

!!! info "Instalação avulsa: não vem por padrão no Kali"

    1. Atualize a lista de pacotes e instale:

        ```bash
        sudo apt update
        sudo apt install -y trivy
        ```

    2. Confira a instalação:

        ```bash
        trivy --version
        ```

    Fontes: [kali.org/tools/trivy](https://www.kali.org/tools/trivy/) e [documentação do Trivy](https://trivy.dev/docs/latest/getting-started/installation/).

??? info "Como funciona"

    O Trivy, da Aqua Security, é escrito em Go. Em uma imagem de contêiner, ele abre cada camada e lista os pacotes do sistema e as dependências da aplicação, como as de `package.json`, `requirements.txt` e `go.mod`.

    Depois, compara cada versão com bases de vulnerabilidades, como NVD e GitHub Security Advisories, que ele baixa e atualiza sozinho. Também analisa repositórios Git, *clusters* Kubernetes e infraestrutura como código.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Vulnerabilidades em imagens | Encontrar CVEs no sistema da imagem e nas dependências. |
| Segredos | Achar chaves e senhas em código e em imagens. |
| Configurações | Encontrar erros em Terraform, Kubernetes, Dockerfile e CloudFormation. |
| SBOM | Documentar as dependências de um artefato. |
| Formatos e códigos de saída | Integrar a *pipelines* e interrompê-los quando houver falha. |

**Escolha quando:** quiser analisar contêineres, dependências e configurações com uma só ferramenta.

**Prefira outra quando:** precisar de políticas próprias e conformidade em infraestrutura como código: use o [Checkov](#112-checkov).

**Sintaxe e Comandos Principais:**

```bash
# Varredura de vulnerabilidades em uma imagem de contêiner, filtrando exclusivamente severidades críticas e altas
trivy image --severity CRITICAL,HIGH <imagem:tag>

# Varredura de um sistema de arquivos local (ex: diretório de um projeto antes do build)
trivy fs <diretorio>

# Auditoria de má configuração em arquivos de Infraestrutura como Código
trivy config <diretorio>

# Varredura com saída estruturada em JSON e código de retorno de falha (útil para gates de CI/CD)
trivy image --exit-code 1 --severity CRITICAL -f json -o <relatorio.json> <imagem:tag>
```

**Exemplo de uso:**

**Situação:** Verificar uma imagem de contêiner sua antes de publicá-la.

```bash
trivy image --exit-code 1 --severity CRITICAL,HIGH minha-imagem:teste
```

**O que observar:** A tabela com pacote, versão instalada, versão corrigida e CVE; o código de saída 1 indica que algo foi encontrado.

**Veja também:** [Semgrep](#113-semgrep) (complemento: encontra falhas no código-fonte) · [Nuclei](03-analise-vulnerabilidades.md#31-nuclei) (complemento: verifica aplicações em execução)

## 11.2 Checkov <span class="tool-version">v3.4.15</span> { #112-checkov data-toc-label="11.2 Checkov" }

<span class="tool-tag">código</span> <span class="tool-tag">contêineres</span> <span class="tool-tag">terminal</span> <span class="tool-tag">automação</span>

**Para que serve:** Verificar erros de segurança em infraestrutura como código, como Terraform e Kubernetes.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Infraestrutura como código, com políticas próprias e conformidade |
| Interface | Terminal |
| Licença | Livre (Apache-2.0) |
| Sistemas | Linux, Windows e macOS |
| No Kali | Instalação avulsa (`pipx install checkov`) |
| Site oficial | [checkov.io](https://www.checkov.io/) |
| Documentação | [checkov.io/1.Welcome](https://www.checkov.io/1.Welcome/What%20is%20Checkov.html) |

!!! info "Instalação avulsa: não vem por padrão no Kali"

    1. Instale com o `pipx`, que isola a ferramenta do Python do sistema:

        ```bash
        pipx install checkov
        pipx ensurepath
        ```

    2. Abra um novo terminal e confira a instalação:

        ```bash
        checkov --version
        ```

    Fontes: [documentação do Checkov](https://www.checkov.io/2.Basics/Installing%20Checkov.html) e [uso do pipx no Kali](https://www.kali.org/docs/general-use/python3-external-packages/).

??? info "Como funciona"

    O Checkov, da Palo Alto Networks, é escrito em Python. Ele lê arquivos de Terraform, CloudFormation, Kubernetes, ARM e Dockerfile e monta um mapa dos recursos e de suas propriedades.

    Sobre esse mapa, aplica mais de mil políticas prontas, que apontam, por exemplo, armazenamento público, rede aberta a qualquer origem ou banco sem criptografia. Assim, o erro aparece antes de a infraestrutura existir. Ele também procura segredos e analisa dependências.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Políticas prontas | Verificar mais de mil regras em Terraform, CloudFormation, Kubernetes, Helm, Dockerfile e ARM. |
| Segredos | Achar senhas e chaves em arquivos de infraestrutura. |
| Políticas próprias | Criar regras da organização em Python ou YAML. |
| Conformidade | Verificar itens de referências como o CIS e o AWS Foundations Benchmark. |
| Exceções registradas | Ignorar casos justificados sem perder o histórico. |

**Escolha quando:** o foco for infraestrutura como código, com políticas e conformidade.

**Prefira outra quando:** precisar analisar imagens de contêiner: use o [Trivy](#111-trivy).

**Sintaxe e Comandos Principais:**

```bash
# Varredura completa de um diretório contendo arquivos de definição de infraestrutura (ex: Terraform)
checkov -d <diretorio>

# Varredura restrita a um único arquivo específico, com saída no formato JUnit (integrável em relatórios de CI)
checkov -f <arquivo.tf> -o junitxml

# Varredura ignorando explicitamente uma verificação específica pelo seu identificador
checkov -d <diretorio> --skip-check <id_da_verificacao>

# Varredura só de arquivos Terraform, com saída compacta
checkov -d <diretorio> --framework terraform --compact
```

**Exemplo de uso:**

**Situação:** Revisar arquivos Terraform de um projeto seu.

```bash
checkov -d ./infraestrutura_terraform --compact
```

**O que observar:** O total de verificações aprovadas e reprovadas e, para cada reprovação, o identificador, o arquivo e as linhas.

**Veja também:** [Semgrep](#113-semgrep) (complemento: encontra falhas no código-fonte) · [Nessus](03-analise-vulnerabilidades.md#32-nessus) (complemento: confere conformidade de sistemas em operação)

## 11.3 Semgrep <span class="tool-version">v1.190.0</span> { #113-semgrep data-toc-label="11.3 Semgrep" }

<span class="tool-tag">código</span> <span class="tool-tag">vulnerabilidades</span> <span class="tool-tag">terminal</span> <span class="tool-tag">automação</span>

**Para que serve:** Encontrar falhas e padrões inseguros em código-fonte.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Código da própria aplicação, com regras fáceis de ler e de criar |
| Interface | Terminal |
| Licença | Livre (LGPL-2.1, edição Community) |
| Sistemas | Linux, Windows e macOS |
| No Kali | Instalação avulsa (`pipx install semgrep`) |
| Site oficial | [semgrep.dev](https://semgrep.dev/) |
| Documentação | [docs.semgrep.dev](https://docs.semgrep.dev/) |

!!! info "Instalação avulsa: não vem por padrão no Kali"

    1. Instale com o `pipx`, que isola a ferramenta do Python do sistema:

        ```bash
        pipx install semgrep
        pipx ensurepath
        ```

    2. Abra um novo terminal e confira a instalação:

        ```bash
        semgrep --version
        ```

    Fontes: [documentação do Semgrep](https://docs.semgrep.dev/getting-started/quickstart) e [uso do pipx no Kali](https://www.kali.org/docs/general-use/python3-external-packages/).

??? info "Como funciona"

    O Semgrep faz análise estática de código (SAST) em várias linguagens, sem precisar compilar. Ele transforma o código em uma árvore que representa sua estrutura e procura nela os padrões descritos nas regras.

    As regras são escritas em YAML e se parecem com o próprio código, com variáveis como `$VAR` para as partes que mudam. Na edição Community, a análise se limita a uma função ou a um arquivo por vez.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Várias linguagens | Analisar código em mais de 30 linguagens, como Python, JavaScript, Go, Java e C. |
| Regras em YAML | Escrever padrões legíveis e flexíveis. |
| Registro de regras | Usar regras prontas, relacionadas ao *OWASP Top 10* e à CWE. |
| Falhas por linguagem | Encontrar problemas como injeção de comandos e desserialização insegura. |
| Execução incremental | Ver só os achados novos desde um *commit*, em *pipelines* de CI/CD. |

**Escolha quando:** quiser encontrar falhas no código-fonte da aplicação.

**Prefira outra quando:** precisar analisar dependências e imagens de contêiner: use o [Trivy](#111-trivy).

**Sintaxe e Comandos Principais:**

```bash
# Varredura de um diretório utilizando um conjunto de regras pré-configurado da comunidade (ex: boas práticas OWASP)
semgrep --config p/owasp-top-ten <diretorio>

# Varredura utilizando um arquivo de regras customizado escrito pelo próprio analista
semgrep --config <regra.yaml> <diretorio>

# Exibição apenas dos achados que não existiam no commit de base (análise incremental)
semgrep --config auto --baseline-commit <commit>

# Varredura com saída estruturada em formato SARIF, integrável a plataformas de gestão de vulnerabilidades
semgrep --config auto --sarif -o <relatorio.sarif> <diretorio>
```

**Exemplo de uso:**

**Situação:** Analisar o código Python de um projeto seu.

```bash
semgrep --config p/python --config p/owasp-top-ten ./src
```

**O que observar:** Cada achado traz a regra, o arquivo, a linha e a explicação do problema.

**Veja também:** [Checkov](#112-checkov) (complemento: verifica infraestrutura como código) · [ZAP](04-seguranca-web-apis.md#42-zap-zed-attack-proxy) (complemento: analisa a aplicação em execução) · [Gitleaks](#114-gitleaks) (complemento: procura segredos no histórico do Git)

## 11.4 Gitleaks <span class="tool-version">v8.30.1</span> { #114-gitleaks data-toc-label="11.4 Gitleaks" }

<span class="tool-tag">código</span> <span class="tool-tag">terminal</span> <span class="tool-tag">automação</span>

**Para que serve:** Encontrar senhas, chaves e *tokens* esquecidos em repositórios Git e em arquivos.

| Ficha rápida | |
| --- | --- |
| Destaca-se em | Segredos no histórico do Git, mesmo os já apagados dos arquivos |
| Interface | Terminal |
| Licença | Livre (MIT) |
| Sistemas | Linux, Windows e macOS |
| No Kali | Instalação avulsa (pacote `gitleaks`) |
| Site oficial | [github.com/gitleaks/gitleaks](https://github.com/gitleaks/gitleaks) |
| Documentação | [README do projeto](https://github.com/gitleaks/gitleaks#readme) |

!!! info "Instalação avulsa: não vem por padrão no Kali"

    1. Atualize a lista de pacotes e instale:

        ```bash
        sudo apt update
        sudo apt install -y gitleaks
        ```

    2. Confira a instalação:

        ```bash
        gitleaks version
        ```

    Fontes: [kali.org/tools/gitleaks](https://www.kali.org/tools/gitleaks/) e [README do Gitleaks](https://github.com/gitleaks/gitleaks#installing).

!!! warning "Projeto sem novos recursos"
    O autor considera o Gitleaks completo e só publicará correções de segurança (verificado em dezembro de 2026). O trabalho dele continua no [Betterleaks](https://github.com/betterleaks/betterleaks), que ainda não está no Kali.

??? info "Como funciona"

    O Gitleaks, escrito em Go, compara o texto com regras para formatos conhecidos, como chaves de serviços de nuvem. Algumas regras também medem a entropia, para separar valores aleatórios de palavras comuns.

    Em um repositório, ele lê cada mudança registrada no histórico. Por isso, acha também o que foi apagado depois. Ele aponta o que parece ser um segredo, mas não testa se a chave ainda funciona.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Histórico do Git | Achar segredos em mudanças antigas. |
| Pastas e arquivos | Verificar conteúdo fora de um repositório. |
| Verificação antes do *commit* | Barrar um segredo antes que ele entre no histórico. |
| Regras próprias | Procurar formatos de chave da sua organização. |
| Lista de achados conhecidos | Mostrar só o que é novo desde a última verificação. |
| Relatórios e códigos de saída | Integrar a *pipelines* e a outras ferramentas. |

**Escolha quando:** quiser saber se há segredos em um repositório, inclusive no histórico.

**Prefira outra quando:** quiser procurar também vulnerabilidades e erros de configuração: use o [Trivy](#111-trivy).

**Atenção:** Troque todo segredo encontrado: apagar o arquivo não o remove do histórico.

**Sintaxe e Comandos Principais:**

```bash
# Verificação de todo o histórico de um repositório
gitleaks git -v <diretorio>

# Verificação de uma pasta ou de um arquivo, sem histórico
gitleaks dir -v <diretorio>

# Só o que está pronto para o próximo commit
gitleaks git --pre-commit --staged -v

# Relatório em JSON, com os segredos ocultos
gitleaks git --redact -f json -r <relatorio.json> <diretorio>

# Só o que não estava no relatório anterior
gitleaks git -v -b <relatorio.json> <diretorio>
```

**Exemplo de uso:**

**Situação:** Verificar um repositório seu antes de torná-lo público.

```bash
gitleaks git -v --redact ./meu-projeto
```

**O que observar:** Cada achado traz a regra, o arquivo, a linha e o *commit*, com o valor oculto por causa do `--redact`. O código de saída 1 indica que algo foi encontrado.

**Veja também:** [Semgrep](#113-semgrep) (complemento: encontra falhas no código-fonte) · [Checkov](#112-checkov) (complemento: verifica infraestrutura como código)

---

<details class="example" id="114-pipeline-integrado-no-github-actions" markdown>
<summary>Exemplo: Semgrep, Checkov e Trivy juntos</summary>

Este *workflow* do GitHub Actions usa Semgrep para o código, Checkov para IaC e Trivy para a imagem de contêiner. Cada verificação interrompe o *pipeline* quando encontra problemas.

```yaml
name: Security Pipeline

on:
  pull_request:
  push:
    branches: [main]

permissions:
  contents: read

jobs:
  security:
    runs-on: ubuntu-latest
    steps:
      - name: Obter código
        uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false

      - name: Analisar código com Semgrep
        run: |
          pipx install semgrep==1.190.0
          semgrep scan --error --config p/python --config p/owasp-top-ten

      - name: Auditar IaC com Checkov
        uses: bridgecrewio/checkov-action@172e92467db810283fc976574dcdd08a704bc432 # v12.3151.0
        with:
          directory: infraestrutura_terraform
          framework: terraform

      - name: Construir imagem
        run: docker build -t api-pagamentos:${{ github.sha }} .

      - name: Verificar imagem com Trivy
        uses: aquasecurity/trivy-action@ed142fd0673e97e23eac54620cfb913e5ce36c25 # v0.36.0
        with:
          image-ref: api-pagamentos:${{ github.sha }}
          severity: CRITICAL,HIGH
          exit-code: "1"
          ignore-unfixed: true
```

!!! note "Mantenha as versões atualizadas"
    As *actions* estão fixadas pelo SHA do *commit* e o Semgrep, pela versão, conferidos em dezembro de 2026. Use uma ferramenta de atualização, como o Dependabot, para receber as correções.

</details>
