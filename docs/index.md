---
description: "Catálogo das principais ferramentas de cibersegurança para Kali Linux, em 11 categorias: o que cada uma faz, para que serve e como é o uso básico."
social:
  cards_layout_options:
    title: Guia de Cibersegurança com Kali Linux
---

# Guia de Cibersegurança com Kali Linux

<picture>
  <source type="image/avif" srcset="assets/img/capa-1024.avif 1024w, assets/img/capa-2048.avif 2048w" sizes="(max-width: 960px) 100vw, 920px">
  <img src="assets/img/capa.webp" width="2048" height="778" alt="Guia Cibersegurança — by Pedro Hackner" fetchpriority="high">
</picture>

Este guia reúne as principais ferramentas de cibersegurança para Kali Linux, divididas em 11 categorias. Para cada ferramenta, explica o que ela faz, para que serve e como é o uso básico. Assim, você descobre as opções de cada categoria e escolhe a mais adequada.

Cada categoria abre com uma tabela que compara as ferramentas. Em seguida, cada uma tem sua própria ficha, com descrição, principais funcionalidades, comandos básicos e um exemplo. Consulte as categorias em qualquer ordem, conforme o que você precisa encontrar.

!!! danger "Uso exclusivamente ético e autorizado"
    Execute as técnicas somente em laboratórios próprios ou ambientes cobertos por autorização formal e regras de engajamento. O operador é responsável por respeitar a legislação, o escopo acordado e a disponibilidade dos sistemas avaliados.

!!! info "Nota sobre versionamento"
    Ao lado do nome de cada ferramenta é indicada a versão estável mais recente identificada em julho de 2026. Essa referência serve como baseline para identificar eventuais mudanças de sintaxe, *flags* descontinuadas ou funcionalidades ausentes em instalações mais antigas. Como diversos projetos possuem ciclos de lançamento contínuos (*rolling release*), recomenda-se sempre confirmar a versão instalada localmente (geralmente via `--version`, `-v` ou `-h`) antes de aplicar os comandos deste documento.

## Instalação das ferramentas

Das 39 ferramentas do guia, 29 já vêm no conjunto padrão do Kali Linux ([`kali-linux-default`](https://www.kali.org/docs/general-use/metapackages/)), conferido em 30 de novembro de 2026. As outras 10 precisam ser instaladas à parte. Cada ficha traz o passo a passo, e a coluna "No Kali" das tabelas indica a situação de cada ferramenta.

| Instalação avulsa | Capítulo | Como é instalada |
| --- | --- | --- |
| [Maltego](01-reconhecimento-osint.md#14-maltego) | 1 | Repositório do Kali (`apt`) |
| [Nessus](03-analise-vulnerabilidades.md#32-nessus) | 3 | Pacote `.deb` do fabricante |
| [OpenVAS/GVM](03-analise-vulnerabilidades.md#33-openvas-greenbone-vulnerability-management) | 3 | Repositório do Kali (`apt`) |
| [ZAP](04-seguranca-web-apis.md#42-zap-zed-attack-proxy) | 4 | Repositório do Kali (`apt`) |
| [BloodHound](06-pos-exploracao-escalonamento.md#63-bloodhound) | 6 | Repositório do Kali (`apt`) |
| [Chisel](07-movimentacao-lateral-persistencia.md#71-chisel) | 7 | Repositório do Kali (`apt`) |
| [Ghidra](10-engenharia-reversa-malware.md#101-ghidra) | 10 | Repositório do Kali (`apt`) |
| [Trivy](11-devsecops-automacao.md#111-trivy) | 11 | Repositório do Kali (`apt`) |
| [Checkov](11-devsecops-automacao.md#112-checkov) | 11 | `pipx` |
| [Semgrep](11-devsecops-automacao.md#113-semgrep) | 11 | `pipx` |

Se o seu Kali foi instalado sem o conjunto padrão (por exemplo, em uma imagem mínima, contêiner ou WSL), instale-o com:

```bash
sudo apt update
sudo apt install -y kali-linux-default
```

## Capítulos

- [1. Reconhecimento Passivo e OSINT](01-reconhecimento-osint.md)
- [2. Enumeração Ativa e Mapeamento de Rede](02-enumeracao-mapeamento-rede.md)
- [3. Análise de Vulnerabilidades](03-analise-vulnerabilidades.md)
- [4. Segurança de Aplicações Web e APIs](04-seguranca-web-apis.md)
- [5. Exploração de Serviços e Bancos de Dados](05-exploracao-servicos-bancos-dados.md)
- [6. Pós-Exploração e Escalonamento de Privilégios](06-pos-exploracao-escalonamento.md)
- [7. Movimentação Lateral e Persistência](07-movimentacao-lateral-persistencia.md)
- [8. Criptoanálise e Quebra de Senhas](08-criptoanalise-senhas.md)
- [9. Auditoria de Redes Sem Fio (Wireless/RF)](09-auditoria-redes-wireless.md)
- [10. Engenharia Reversa e Análise de Malware](10-engenharia-reversa-malware.md)
- [11. DevSecOps e Automação de Segurança](11-devsecops-automacao.md)
- [Conclusão](conclusao.md)
