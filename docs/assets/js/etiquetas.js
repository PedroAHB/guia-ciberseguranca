// Etiquetas das fichas viram links para o índice filtrado, e o índice ganha o filtro.
// Tudo sai das etiquetas já presentes na página; sem JavaScript, elas continuam como texto.
document$.subscribe(() => {
  const indice = new URL("indice-ferramentas/", __md_scope)
  for (const etiqueta of document.querySelectorAll("p > .tool-tag")) {
    const nome = etiqueta.textContent
    const link = document.createElement("a")
    link.className = "tool-tag"
    link.href = `${indice}?${new URLSearchParams({ etiqueta: nome })}`
    link.textContent = nome
    link.setAttribute("aria-label", `Ferramentas com a etiqueta ${nome}`)
    etiqueta.replaceWith(link)
  }

  const tabela = document.querySelector("td .tool-tag")?.closest("table")
  if (!tabela) return
  const linhas = [...tabela.tBodies[0].rows].map(tr => ({
    tr, nomes: [...tr.querySelectorAll(".tool-tag")].map(e => e.textContent),
  }))
  const pedidas = new URLSearchParams(location.search).getAll("etiqueta")

  const filtro = document.createElement("form")
  filtro.className = "filtro"
  filtro.innerHTML = `<fieldset><legend>Filtrar por etiqueta</legend></fieldset>
    <p><span role="status"></span> <button type="reset" class="md-button">Limpar filtro</button></p>`
  const caixas = [...new Set(linhas.flatMap(l => l.nomes))].sort((a, b) => a.localeCompare(b, "pt")).map(nome => {
    const rotulo = document.createElement("label")
    const caixa = document.createElement("input")
    caixa.type = "checkbox"
    caixa.name = "etiqueta"
    caixa.value = nome
    caixa.checked = pedidas.includes(nome)
    rotulo.append(caixa, nome)
    filtro.firstChild.append(rotulo)
    return caixa
  })

  const aplicar = () => {
    const marcadas = caixas.filter(c => c.checked).map(c => c.value)
    const visiveis = linhas.filter(l => marcadas.every(m => l.nomes.includes(m)))
    for (const l of linhas) l.tr.hidden = !visiveis.includes(l)
    // Desativa o que não combinaria com nenhuma ferramenta visível.
    for (const c of caixas) c.disabled = !c.checked && !visiveis.some(l => l.nomes.includes(c.value))
    filtro.querySelector("[role=status]").textContent = `${visiveis.length} de ${linhas.length} ferramentas`
    filtro.querySelector("button").hidden = !marcadas.length
    return marcadas
  }
  const mudar = () => {
    const url = new URL(location.href)
    url.searchParams.delete("etiqueta")
    for (const m of aplicar()) url.searchParams.append("etiqueta", m)
    history.replaceState(history.state, "", url)
  }
  filtro.addEventListener("change", mudar)
  filtro.addEventListener("submit", e => e.preventDefault())
  filtro.addEventListener("reset", e => {
    e.preventDefault() // o reset nativo voltaria às etiquetas que vieram no endereço
    for (const c of caixas) c.checked = false
    mudar()
    caixas[0].focus() // o botão some; sem isto, o foco do teclado se perderia
  })
  aplicar()
  ;(tabela.closest(".md-typeset__scrollwrap") ?? tabela).before(filtro)
})
