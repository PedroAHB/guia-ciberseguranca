// No fim de cada ficha, um link abre o formulário de erro (.github/ISSUE_TEMPLATE/content_error.yml)
// com a página e a ferramenta preenchidas. Os nomes "page" e "tool" são os ids dos campos de lá.
document$.subscribe(() => {
  const repositorio = document.querySelector("a.md-source")?.href
  if (!repositorio) return
  for (const selo of document.querySelectorAll("h2 > .tool-version")) {
    const titulo = selo.parentElement
    const nome = titulo.firstChild.textContent.replace(/^\d+\.\d+ /, "").trim()
    let fim = titulo.nextElementSibling
    while (fim && !fim.textContent.startsWith("Veja também:")) fim = fim.nextElementSibling
    if (!fim) continue

    const link = document.createElement("a")
    link.href = `${repositorio}/issues/new?${new URLSearchParams({
      template: "content_error.yml",
      title: `docs: erro na ficha ${nome}`,
      page: `${location.origin}${location.pathname}#${titulo.id}`,
      tool: `${nome} ${selo.textContent}`,
    })}`
    link.textContent = "Avisar erro nesta ficha"
    link.setAttribute("aria-label", `Avisar erro nesta ficha: ${nome}`)
    const aviso = document.createElement("p")
    aviso.className = "avisar-erro"
    aviso.append(link)
    fim.after(aviso)
  }
})
