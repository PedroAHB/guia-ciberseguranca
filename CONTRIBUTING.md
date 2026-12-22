# Como contribuir

Obrigado pelo interesse em melhorar o **Guia Cibersegurança**! Este documento descreve como propor correções e conteúdo novo, e as regras de segurança e ética que valem para todas as contribuições.

> **Encontrou uma vulnerabilidade no site, nos workflows ou nas dependências?** Não abra issue nem PR público. Siga o [SECURITY.md](SECURITY.md).

## Antes de começar

1. Procure uma issue existente ou abra uma nova usando os formulários disponíveis: erro no conteúdo, problema no site ou sugestão de conteúdo.
2. Para capítulos ou seções novas, alinhe a proposta na issue antes de escrever.

## Ambiente local

Pré-requisitos: Python 3.11.5+ e Git.

```bash
git clone https://github.com/PedroAHB/guia-ciberseguranca.git
cd guia-ciberseguranca

python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Hooks de pre-commit (obrigatório)
pip install pre-commit
pre-commit install

mkdocs serve                       # http://127.0.0.1:8000
```

Antes de abrir o PR, confirme que o build passa sem avisos:

```bash
mkdocs build --strict
```

O hook do [gitleaks](https://github.com/gitleaks/gitleaks) roda em todo commit e bloqueia segredos detectados. **Não use `git commit --no-verify`** para contorná-lo. Se for um falso positivo num exemplo didático, veja a seção [Exemplos e dados fictícios](#exemplos-e-dados-fictícios).

## Estrutura

| Caminho | Conteúdo |
| ------- | -------- |
| `docs/NN-*.md` | Capítulos do guia, um por categoria de ferramentas |
| `docs/assets/` | Imagens e CSS |
| `overrides/` | Templates customizados do tema Material |
| `scripts/` | Verificações usadas no CI |
| `mkdocs.yml` | Configuração do site e navegação (`nav:`) |

Ao criar uma página nova, adicione-a ao `nav:` do `mkdocs.yml`.

## Modelo de ficha

Cada ferramenta é uma ficha com os mesmos campos, nesta ordem:

1. Título `## N.M Nome <span class="tool-version">versão</span> { #id-estável data-toc-label="N.M Nome curto" }`. O nome curto aparece no sumário e em todos os links para a ficha
2. Etiquetas, de 2 a 4, com ao menos uma de assunto e uma de forma de uso: `<span class="tool-tag">rede</span> <span class="tool-tag">terminal</span>`
3. `**Para que serve:**`, uma frase de até 20 palavras, começando por verbo
4. Tabela `Ficha rápida`, com Destaca-se em, Interface, Licença, Sistemas, No Kali, Site oficial e Documentação, nessa ordem. Em "Destaca-se em", diga em poucas palavras, sem jargão, por que escolher esta ferramenta e não outra da categoria, sem repetir "Para que serve". Use só fontes oficiais e escreva "não confirmado" quando não houver fonte
5. Quadro `!!! info "Instalação avulsa: não vem por padrão no Kali"`, com passos numerados e fontes, **só** para ferramentas fora do conjunto `kali-linux-default`
6. Bloco recolhível `??? info "Como funciona"`, com 2 ou 3 parágrafos curtos, até cerca de 80 palavras: como a ferramenta trabalha e o que isso significa para quem usa
7. `Principais Funcionalidades`, em tabela `Função` / `Para que é útil`, sem detalhar como executar
8. `**Escolha quando:**` e `**Prefira outra quando:**`, uma frase cada; a segunda termina com link para outra ferramenta do guia
9. `**Atenção:**`, opcional, com o principal cuidado em uma frase
10. `Sintaxe e Comandos Principais`
11. `**Exemplo de uso:**`, com até 90 palavras: `**Situação:**` (uma frase, em laboratório próprio e sem história de invasão), um bloco de comando e `**O que observar:**` (até 40 palavras). Cada exemplo vale sozinho, sem depender de outra ficha
12. `**Veja também:**`, com 2 ou 3 links para outras fichas separados por ` · `, cada um seguido de `(alternativa: …)` ou `(complemento: …)`, com até 8 palavras. Não repita a de "Prefira outra quando" nem descreva sequência de uso; toda ferramenta precisa receber ao menos um desses links

O capítulo só tem fichas numeradas. Um exemplo que reúna várias ferramentas fica no fim, recolhido, depois de uma linha `---`.

As etiquetas usam um vocabulário fechado, de até 15:

| Tipo | Etiquetas |
| ---- | --------- |
| Assunto | `osint`, `rede`, `vulnerabilidades`, `web`, `senhas`, `active-directory`, `windows`, `wi-fi`, `binários`, `tráfego`, `contêineres`, `código` |
| Forma de uso | `terminal`, `interface-gráfica` (inclui painel no navegador), `automação` |

Para mudar o vocabulário, atualize esta tabela e as constantes `ASSUNTO` e `FORMA` do script.

### Páginas geradas

As tabelas de abertura dos capítulos, o [índice](docs/indice-ferramentas.md), os cartões, os totais, a lista de instalação da home e o `docs/catalogo.json` saem das fichas. **Não edite o que está entre `<!-- gerado: … -->` e `<!-- /gerado -->`.** Depois de criar ou mudar uma ficha, rode:

```bash
python scripts/gera_paginas.py
```

Outros programas podem usar o `catalogo.json`. Se renomear ou remover um campo dele, aumente o número em `formato`.

O guia em PDF também é gerado, a cada publicação, por `scripts/gera_pdf.py`, com a aparência definida em `scripts/pdf.css`. Para gerá-lo no seu computador, indique o Chrome na variável `PDF_CHROME`: `PDF_CHROME=google-chrome mkdocs build`.

À mão, só falta citar a ferramenta em ao menos uma linha de [Qual ferramenta usar?](docs/qual-ferramenta.md), com um asterisco (`\*`) se for de instalação avulsa. Outros quadros de aviso são opcionais.

Se a ficha usar um termo técnico que um iniciante não conheça, acrescente-o ao [Glossário](docs/glossario.md), em ordem alfabética.

O build check confere esse formato em cada PR. Para rodar localmente:

```bash
python scripts/check_fichas.py
```

Ao adotar um campo novo no modelo, atualize a lista `CAMPOS` do script.

## Padrões de conteúdo

- Siga a estrutura de cabeçalhos e o formato dos blocos de comando já usados nos capítulos.
- Informe a **versão da ferramenta** sobre a qual o conteúdo foi escrito.
- Ao conferir as versões de um capítulo, atualize `revisado: AAAA-MM-DD` no front matter; a data aparece no fim da página.
- Toda segunda, o workflow `versoes.yml` lista em uma única issue as fichas com versão vencida. Uma ferramenta nova só precisa de configuração se o "Site oficial" não for o GitHub: acrescente a fonte em `FONTES`, em `scripts/confere_versoes.py`.
- Toda segunda, o workflow `comandos.yml` instala as ferramentas em um Kali e lista em outra issue os programas e as opções das fichas que não existem mais. Ele só lê a ajuda e o manual. Se uma opção existir, mas a ajuda não a mostrar, confirme no código do projeto e acrescente em `SEM_AJUDA`, em `scripts/confere_comandos.py`.
- Cite a **fonte oficial** (documentação, man page ou repositório do projeto) para comandos e parâmetros.
- Nos comandos, escreva `<marcador>` onde o leitor deve pôr um valor, com nomes já usados no guia (`<alvo>`, `<rede>`, `<arquivo>`, `<wordlist>`). Use colchetes só quando fizerem parte da sintaxe.
- Escreva em português, mantendo termos técnicos consagrados em inglês em *itálico*.

## Ética e segurança do conteúdo

### Uso autorizado
- Toda técnica ofensiva deve vir acompanhada de aviso de que só pode ser aplicada em ambientes próprios, laboratórios ou com **autorização formal por escrito**.
- Comandos destrutivos ou que possam causar indisponibilidade (DoS, *fuzzing* agressivo, alteração de dados) devem trazer aviso explícito do risco.
- Não serão aceitos conteúdos voltados a atacar alvos específicos reais, nem *malware* funcional ou *payloads* armados além do necessário para fins didáticos.

### Exemplos e dados fictícios
- Use apenas alvos fictícios ou reservados para documentação:
  - domínios: `example.com`, `example.org`, `*.example`
  - IPv4: `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24` (RFC 5737)
  - IPv6: `2001:db8::/32` (RFC 3849)
  - ambientes de laboratório próprios ou intencionalmente vulneráveis (DVWA, Metasploitable, HTB/THM etc.)
- **Nunca** inclua saídas de varreduras de ambientes reais, IPs ou domínios de terceiros, dados pessoais, hashes quebrados ou credenciais reais, nem mesmo de laboratório.
- Valores de exemplo de tokens e chaves devem ser obviamente fictícios (`AKIAIOSFODNN7EXAMPLE`, `xxxx-xxxx`). Se o gitleaks barrar um exemplo legítimo, adicione o comentário `gitleaks:allow` à linha e justifique no PR.

### Segredos
- Este projeto **não precisa de segredos** para build ou deploy: o workflow usa apenas o `GITHUB_TOKEN`.
- Se um segredo for commitado por engano, **considere-o comprometido**: revogue-o imediatamente e avise o mantenedor. Apagar o arquivo num commit novo não o remove do histórico.

## Fluxo de trabalho

1. Crie uma branch a partir da `main` atualizada:
   ```bash
   git switch main && git pull --ff-only
   git switch -c <tipo>/<descricao-curta>
   ```
2. Mantenha cada PR pequeno e focado em **um único assunto**.
3. Abra o PR para a `main` e preencha o template, incluindo o **checklist de segurança**.
4. O merge é feito pelo mantenedor. Cada merge na `main` publica o site automaticamente no GitHub Pages.

## Padrão de commits

Usamos [Conventional Commits](https://www.conventionalcommits.org/pt-br/v1.0.0/):

| Tipo | Uso |
| ---- | --- |
| `docs` | Conteúdo do guia e documentação |
| `fix` | Correção de erro no site, link ou comando |
| `feat` | Melhoria no site (tema, navegação, recursos) |
| `ci` | Workflows |
| `build` | Dependências e build |
| `chore` | Manutenção sem mudança visível |

Para registrar coautoria, adicione ao final da mensagem, após uma linha em branco:

```
Co-authored-by: Nome <email>
```

## Dependências e GitHub Actions

- As dependências diretas ficam em `requirements.in`, em versão exata (`==`). O `requirements.txt` é gerado a partir dele, com o hash de cada pacote: não o edite à mão. Depois de mudar o `requirements.in`, instale o `pip-tools` e rode `pip-compile --generate-hashes --strip-extras requirements.in`.
- Workflows declaram `permissions:` mínimas e fixam actions pelo **SHA completo**, com a versão em comentário.
- Evite `pull_request_target` e não interpole `${{ github.event.* }}` diretamente em `run:`.

## Licença

Ao contribuir, você concorda que o conteúdo textual enviado seja licenciado sob a mesma licença do projeto, [CC BY 4.0](LICENSE). Não envie material de terceiros (textos, imagens, diagramas) sem permissão ou licença compatível.
