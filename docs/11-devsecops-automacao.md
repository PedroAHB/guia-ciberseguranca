---
description: "Ferramentas DevSecOps para automatizar SAST, segurança de contêineres e análise de infraestrutura como código."
---

# 11. DevSecOps e Automação de Segurança

Esta seção final rompe com o paradigma reativo do *pentest* tradicional (auditoria pontual sobre um sistema já implantado) para adotar uma postura preventiva e contínua. O foco recai sobre ferramentas operáveis via CLI, projetadas para integração nativa em *pipelines* de Integração e Entrega Contínuas (CI/CD), permitindo a detecção automatizada de vulnerabilidades em artefatos de *software*, imagens de contêiner e definições de Infraestrutura como Código (IaC) antes que atinjam o ambiente de produção.

!!! tip "Use códigos de saída como *quality gates*"
    Configure as ferramentas para retornar um código diferente de zero quando os critérios de risco forem violados. Dessa forma, o próprio sistema de CI bloqueia a promoção do artefato sem depender de análise manual.

| Ferramenta | Para que serve | Destaca-se em | Interface | Licença | No Kali |
| --- | --- | --- | --- | --- | --- |
| [Trivy](#111-trivy) | Encontrar vulnerabilidades, segredos e erros de configuração em contêineres, código e infraestrutura. | Imagens, dependências, segredos e configurações; categoria: SCA, contêineres e IaC; saída em CI: SARIF, JSON, SBOM e código de saída | Terminal | Livre (Apache-2.0) | [Instalação avulsa](#111-trivy) |
| [Checkov](#112-checkov) | Verificar erros de segurança em infraestrutura como código, como Terraform e Kubernetes. | Terraform, Kubernetes, CloudFormation e outros; categoria: IaC; saída em CI: CLI, JSON, JUnit XML e SARIF | Terminal | Livre (Apache-2.0) | [Instalação avulsa](#112-checkov) |
| [Semgrep](#113-semgrep) | Encontrar falhas e padrões inseguros em código-fonte. | Código-fonte por padrões e análise semântica; categoria: SAST; saída em CI: SARIF, JSON e resultados incrementais | Terminal | Livre (LGPL-2.1, edição Community) | [Instalação avulsa](#113-semgrep) |

## 11.1 Trivy — v0.72.0 { #111-trivy }

<span class="tool-tag">contêineres</span> <span class="tool-tag">vulnerabilidades</span> <span class="tool-tag">terminal</span> <span class="tool-tag">automação</span>

**Para que serve:** Encontrar vulnerabilidades, segredos e erros de configuração em contêineres, código e infraestrutura.

| Ficha rápida | |
| --- | --- |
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

    O Trivy, desenvolvido em Go pela Aqua Security, é um *scanner* de segurança unificado e abrangente, projetado para consolidar múltiplas superfícies de análise (imagens de contêiner, sistemas de arquivos, repositórios Git e definições IaC) em uma única ferramenta de execução rápida.

    Em baixo nível, ao analisar uma imagem de contêiner, o Trivy realiza a extração e a inspeção das camadas (*layers*) do sistema de arquivos, identificando o gerenciador de pacotes do sistema operacional base (apt, apk, yum) e as dependências de linguagens de aplicação (package.json, requirements.txt, go.mod), correlacionando cada versão identificada contra múltiplos bancos de dados de vulnerabilidades (NVD, GitHub Security Advisories, distribuições Linux) mantidos em cache local para varreduras subsequentes de alta velocidade, sem exigir conectividade repetida com serviços externos.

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
trivy image --severity CRITICAL,HIGH [nome_da_imagem:tag]

# Varredura de um sistema de arquivos local (ex: diretório de um projeto antes do build)
trivy fs [caminho_do_diretorio]

# Auditoria de má configuração em arquivos de Infraestrutura como Código
trivy config [caminho_do_diretorio_iac]

# Varredura com saída estruturada em JSON e código de retorno de falha (útil para gates de CI/CD)
trivy image --exit-code 1 --severity CRITICAL -f json -o [relatorio.json] [nome_da_imagem:tag]
```

**Exemplo de uso:**

**Situação:** Verificar uma imagem de contêiner sua antes de publicá-la.

```bash
trivy image --exit-code 1 --severity CRITICAL,HIGH minha-imagem:teste
```

**O que observar:** A tabela com pacote, versão instalada, versão corrigida e CVE; o código de saída 1 indica que algo foi encontrado.

## 11.2 Checkov — v3.3.8 { #112-checkov }

<span class="tool-tag">código</span> <span class="tool-tag">contêineres</span> <span class="tool-tag">terminal</span> <span class="tool-tag">automação</span>

**Para que serve:** Verificar erros de segurança em infraestrutura como código, como Terraform e Kubernetes.

| Ficha rápida | |
| --- | --- |
| Interface | Terminal |
| Licença | Livre (Apache-2.0) |
| Sistemas | Linux e macOS (Windows: não confirmado) |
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

    O Checkov, desenvolvido em Python pela Bridgecrew (Palo Alto Networks), é uma ferramenta de análise estática (SAST) especializada exclusivamente na auditoria de Infraestrutura como Código (IaC). Em baixo nível, a ferramenta realiza o *parsing* sintático completo de arquivos de definição de infraestrutura (Terraform, CloudFormation, Kubernetes YAML, ARM Templates, Dockerfile), convertendo-os em uma representação de grafo abstrato de recursos e suas propriedades.

    Sobre essa representação estruturada, a ferramenta aplica centenas de políticas de segurança predefinidas (*policy-as-code*), verificando programaticamente violações de práticas recomendadas — como *buckets* de armazenamento configurados com acesso público, grupos de segurança de rede permitindo tráfego irrestrito (0.0.0.0/0) ou bancos de dados provisionados sem criptografia em repouso — antes que a infraestrutura seja de fato provisionada no ambiente de nuvem.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Políticas prontas | Verificar centenas de regras em Terraform, CloudFormation, Kubernetes, Helm, Dockerfile e ARM. |
| Segredos | Achar senhas e chaves em arquivos de infraestrutura. |
| Políticas próprias | Criar regras da organização em Python ou YAML. |
| Conformidade | Relacionar resultados a CIS, PCI-DSS, SOC2 e HIPAA. |
| Exceções registradas | Ignorar casos justificados sem perder o histórico. |

**Escolha quando:** o foco for infraestrutura como código, com políticas e conformidade.

**Prefira outra quando:** precisar analisar imagens de contêiner: use o [Trivy](#111-trivy).

**Sintaxe e Comandos Principais:**

```bash
# Varredura completa de um diretório contendo arquivos de definição de infraestrutura (ex: Terraform)
checkov -d [caminho_do_diretorio]

# Varredura restrita a um único arquivo específico, com saída no formato JUnit (integrável em relatórios de CI)
checkov -f [caminho_do_arquivo.tf] -o junitxml

# Varredura ignorando explicitamente uma verificação específica pelo seu identificador
checkov -d [caminho_do_diretorio] --skip-check [ID_da_verificacao]

# Varredura filtrando exclusivamente por um framework de conformidade regulatório específico
checkov -d [caminho_do_diretorio] --framework terraform --compact
```

**Exemplo de uso:**

**Situação:** Revisar arquivos Terraform de um projeto seu.

```bash
checkov -d ./infraestrutura_terraform --compact
```

**O que observar:** O total de verificações aprovadas e reprovadas e, para cada reprovação, o identificador, o arquivo e as linhas.

## 11.3 Semgrep — v1.170.0 { #113-semgrep }

<span class="tool-tag">código</span> <span class="tool-tag">vulnerabilidades</span> <span class="tool-tag">terminal</span> <span class="tool-tag">automação</span>

**Para que serve:** Encontrar falhas e padrões inseguros em código-fonte.

| Ficha rápida | |
| --- | --- |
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

    O Semgrep, desenvolvido em OCaml/Python pela Semgrep Inc. (anteriormente r2c), é uma ferramenta de análise estática de código-fonte (SAST) *multi-linguagem*, arquitetada para detectar padrões de vulnerabilidade e má prática de programação sem a necessidade de compilar o código analisado.

    Em baixo nível, a ferramenta realiza o *parsing* do código-fonte em uma Árvore de Sintaxe Abstrata (AST) genérica e independente de linguagem, sobre a qual aplica regras de correspondência de padrões (*pattern matching*) escritas em uma sintaxe declarativa YAML que se assemelha intencionalmente ao próprio código-fonte alvo, mas com suporte a metavariáveis (ex: $VAR) que capturam expressões arbitrárias.

    Essa abordagem permite que analistas de segurança escrevam regras customizadas de detecção (ex: identificar chamadas a funções de execução de comando concatenadas com entrada de usuário não sanitizada) com uma curva de aprendizado significativamente menor do que a exigida por ferramentas SAST tradicionais baseadas em análise de fluxo de dados complexa.

**Principais Funcionalidades:**

| Função | Para que é útil |
| --- | --- |
| Várias linguagens | Analisar código em Python, JavaScript, Go, Java, C e outras. |
| Regras em YAML | Escrever padrões legíveis e flexíveis. |
| Registro de regras | Usar regras prontas, relacionadas ao *OWASP Top 10* e à CWE. |
| Falhas por linguagem | Encontrar problemas como injeção de comandos e desserialização insegura. |
| Execução incremental | Analisar só o que mudou, em *pipelines* de CI/CD. |

**Escolha quando:** quiser encontrar falhas no código-fonte da aplicação.

**Prefira outra quando:** precisar analisar dependências e imagens de contêiner: use o [Trivy](#111-trivy).

**Sintaxe e Comandos Principais:**

```bash
# Varredura de um diretório utilizando um conjunto de regras pré-configurado da comunidade (ex: boas práticas OWASP)
semgrep --config p/owasp-top-ten [caminho_do_diretorio]

# Varredura utilizando um arquivo de regras customizado escrito pelo próprio analista
semgrep --config [caminho_regra_customizada.yaml] [caminho_do_diretorio]

# Varredura restrita exclusivamente aos arquivos alterados em relação a uma branch base (análise incremental)
semgrep --config auto --baseline-commit [hash_do_commit_base]

# Varredura com saída estruturada em formato SARIF, integrável a plataformas de gestão de vulnerabilidades
semgrep --config auto --sarif -o [relatorio.sarif] [caminho_do_diretorio]
```

**Exemplo de uso:**

**Situação:** Analisar o código Python de um projeto seu.

```bash
semgrep --config p/python --config p/owasp-top-ten ./src
```

**O que observar:** Cada achado traz a regra, o arquivo, a linha e a explicação do problema.

## 11.4 Pipeline integrado no GitHub Actions

O exemplo abaixo aplica as três camadas em um único *workflow*: Semgrep para o código, Checkov para IaC e Trivy para a imagem de contêiner. Cada etapa funciona como um *quality gate* independente.

```yaml
name: Security Pipeline

on:
  pull_request:
  push:
    branches: [main]

permissions:
  contents: read
  security-events: write

jobs:
  security:
    runs-on: ubuntu-latest
    steps:
      - name: Obter código
        uses: actions/checkout@v4

      - name: Analisar código com Semgrep
        uses: semgrep/semgrep-action@v1
        with:
          config: >-
            p/python
            p/owasp-top-ten

      - name: Auditar IaC com Checkov
        uses: bridgecrewio/checkov-action@v12
        with:
          directory: infraestrutura_terraform
          framework: terraform

      - name: Construir imagem
        run: docker build -t api-pagamentos:${{ github.sha }} .

      - name: Verificar imagem com Trivy
        uses: aquasecurity/trivy-action@0.28.0
        with:
          image-ref: api-pagamentos:${{ github.sha }}
          severity: CRITICAL,HIGH
          exit-code: "1"
          ignore-unfixed: true
```

!!! note "Fixe versões e mantenha as ações atualizadas"
    Em ambientes corporativos, fixe ações por *commit SHA* revisado e use ferramentas de atualização automática, como Dependabot, para reduzir riscos na cadeia de suprimentos do próprio pipeline.
