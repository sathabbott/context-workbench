(() => {
  // Keep literal option text intact for readers who copy an inline command.
  for (const code of document.querySelectorAll("article :not(pre) > code")) {
    if (code.childElementCount || !code.textContent.includes("--")) continue
    const parts = code.textContent.split(/(--[a-z][a-z0-9-]*)/g)
    for (let i = 1; i < parts.length; i += 2) {
      const option = document.createElement("span")
      option.className = "option"
      option.textContent = parts[i]
      parts[i] = option
    }
    code.replaceChildren(...parts)
  }

  // Reuse the theme’s checkboxes, backdrop and touch controls.
  const title = document.querySelector(".md-header__title")
  const outline = document.querySelector(".md-sidebar-button")
  if (outline && title) {
    outline.textContent = "On this page"
    title.after(outline)
  }

  function menu(button, checkbox, panel, label) {
    if (!button || !checkbox || !panel) return
    panel.id = checkbox.id + "-panel"
    button.setAttribute("role", "button")
    button.setAttribute("aria-label", label)
    button.setAttribute("aria-controls", panel.id)
    button.tabIndex = 0
    const expanded = () => button.setAttribute("aria-expanded", checkbox.checked)
    expanded()
    checkbox.addEventListener("change", () => {
      expanded()
      if (checkbox.checked) {
        const first = panel.querySelector("a[href]")
        first?.focus({ preventScroll: true })
        first?.scrollIntoView({ block: "nearest" })
      } else {
        button.focus({ preventScroll: true })
      }
    })
    button.addEventListener("keydown", event => {
      if (event.key === "Enter" || event.key === " ") {
        event.preventDefault()
        button.click()
      }
    })
    document.addEventListener("keydown", event => {
      if (event.key === "Escape" && checkbox.checked) {
        event.preventDefault()
        checkbox.click()
      }
    })
    document.addEventListener("focusin", event => {
      if (checkbox.checked && event.target !== button && !panel.contains(event.target)) {
        checkbox.click()
      }
    })
    panel.addEventListener("click", event => {
      const link = event.target.closest('a[href^="#"]')
      if (!link || !checkbox.checked) return
      const heading = document.getElementById(decodeURIComponent(link.hash.slice(1)))
      checkbox.click()
      if (heading) {
        heading.tabIndex = -1
        heading.focus({ preventScroll: true })
      }
    })
  }

  menu(document.querySelector(".md-header [for=__drawer]"),
       document.getElementById("__drawer"), document.querySelector(".md-sidebar--primary"),
       "Open navigation")
  menu(outline, document.getElementById("__toc"),
       document.querySelector(".md-sidebar--secondary .md-sidebar__inner"), "On this page")
})()
