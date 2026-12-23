// Monta a comparação de comparar.md a partir do catalogo.json, que é gerado das fichas.
// Sem JavaScript, ou se o catálogo não carregar, fica o texto que já está na página.
document$.subscribe(async () => {
  const area = document.querySelector(".comparador")
  if (!area) return
  area.hidden = true // sem isto, o texto de falha piscaria durante o carregamento
  const catalogo = await fetch(new URL("catalogo.json", __md_scope)).then(r => r.ok ? r.json() : null).catch(() => null)
  area.hidden = false
  if (!catalogo) return
  const { fonte, ferramentas } = catalogo

  const criar = (nome, texto, atributos = {}) => {
    const elemento = Object.assign(document.createElement(nome), atributos)
    elemento.append(texto)
    return elemento
  }
  const link = (texto, href) => criar("a", texto, { href })
  const linhas = [
    ["Para que serve", f => f.para_que_serve],
    ["Escolha quando", f => f.escolha_quando],
    ["Destaca-se em", f => f.destaca_se_em],
    ["Categoria", f => `${f.capitulo}. ${f.categoria}`],
    ["Interface", f => f.interface],
    ["Licença", f => f.licenca],
    ["Sistemas", f => f.sistemas],
    ["No Kali", f => f.instalacao_no_kali],
    ["Versão", f => f.versao],
    ["Etiquetas", f => f.etiquetas.join(", ")],
    ["Site oficial", f => link(new URL(f.site_oficial).hostname.replace("www.", ""), f.site_oficial)],
  ]

  const pedidas = new URLSearchParams(location.search).getAll("ferramenta").filter(id => ferramentas.some(f => f.id === id))
  const form = criar("form", "", { className: "comparar" })
  const campos = ["Primeira ferramenta", "Segunda ferramenta", "Terceira (opcional)"].map((nome, i) => {
    const campo = criar("select", new Option("Escolha…", ""), { name: "ferramenta" })
    for (const categoria of new Set(ferramentas.map(f => f.categoria))) {
      const grupo = criar("optgroup", "", { label: categoria })
      for (const f of ferramentas) if (f.categoria === categoria) grupo.append(new Option(f.nome, f.id))
      campo.append(grupo)
    }
    campo.value = [...new Set(pedidas)][i] ?? ""
    const rotulo = criar("label", nome)
    rotulo.append(campo)
    form.append(rotulo)
    return campo
  })
  const situacao = criar("p", "")
  situacao.setAttribute("role", "status")
  const quadro = criar("div", "", { className: "md-typeset__scrollwrap", tabIndex: 0 })
  quadro.setAttribute("role", "region")
  quadro.setAttribute("aria-label", "Comparação das ferramentas")

  const mostrar = () => {
    const ids = campos.map(c => c.value).filter(Boolean)
    // A mesma ferramenta não pode ser escolhida duas vezes.
    for (const c of campos) for (const o of c.options) o.disabled = o.value !== c.value && ids.includes(o.value)
    const escolhidas = ids.map(id => ferramentas.find(f => f.id === id))
    const nomes = new Intl.ListFormat("pt-BR").format(escolhidas.map(f => f.nome))
    situacao.textContent = ids.length > 1 ? `Comparando ${nomes}.` : "Escolha pelo menos duas ferramentas."
    quadro.hidden = ids.length < 2
    if (quadro.hidden) return ids

    const tabela = criar("table", "")
    const topo = tabela.createTHead().insertRow()
    topo.append(criar("td", ""), ...escolhidas.map(f => criar("th", link(f.nome, new URL(f.pagina.replace(fonte, ""), __md_scope)), { scope: "col" })))
    const corpo = tabela.createTBody()
    for (const [nome, valor] of linhas) corpo.insertRow().append(criar("th", nome, { scope: "row" }), ...escolhidas.map(f => criar("td", valor(f))))
    quadro.replaceChildren(tabela)
    return ids
  }
  form.addEventListener("submit", e => e.preventDefault())
  form.addEventListener("change", () => {
    const url = new URL(location.href)
    url.searchParams.delete("ferramenta")
    for (const id of mostrar()) url.searchParams.append("ferramenta", id)
    history.replaceState(history.state, "", url)
  })
  mostrar()
  area.replaceChildren(form, situacao, quadro)
})
