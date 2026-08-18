import os
import shutil
from datetime import datetime

CATEGORIAS = ["frontend", "backend", "automations", "devops", "outros"]


def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')


def formatar_slug(texto):
    return texto.lower().strip().replace(" ", "-")


def listar_skills():
    skills_encontradas = []
    id_atual = 1
    for cat in CATEGORIAS:
        if os.path.exists(cat):
            for pasta in sorted(os.listdir(cat)):
                caminho_pasta = os.path.join(cat, pasta)
                if os.path.isdir(caminho_pasta):
                    readme_path = os.path.join(caminho_pasta, "README.md")
                    tech, status, title = "Não informada", "Planejado", pasta.replace("-", " ").title()
                    if os.path.exists(readme_path):
                        with open(readme_path, "r", encoding="utf-8") as f:
                            for linha in f:
                                if "tecnologia:" in (inline := linha.lower()):
                                    tech = linha.split(":")[-1].replace('"', '').replace("'", "").strip()
                                if "status:" in inline:
                                    status = linha.split(":")[-1].replace('"', '').replace("'", "").strip()
                                if "title:" in inline:
                                    title = linha.split(":")[-1].replace('"', '').replace("'", "").strip()
                    skills_encontradas.append({
                        "id": id_atual, "nome": title, "slug": pasta, "categoria": cat,
                        "tecnologia": tech, "status": status, "caminho": caminho_pasta,
                        "readme_caminho": os.path.relpath(readme_path) if os.path.exists(readme_path) else "#"
                    })
                    id_atual += 1
    return skills_encontradas


def gerar_homepage_html():
    skills = listar_skills()
    cartoes_html = ""
    for s in skills:
        status_limpo = s['status'].lower()
        cor_status = "#d1fae5" if "conclu" in status_limpo else "#fef3c7"
        texto_status = "#065f46" if "conclu" in status_limpo else "#92400e"
        cartoes_html += f"""
        <div class="card">
            <div class="card-header">
                <span class="badge badge-cat">{s['categoria'].upper()}</span>
                <span class="badge" style="background-color: {cor_status}; color: {texto_status};">{s['status']}</span>
            </div>
            <h3 class="card-title">{s['nome']}</h3>
            <p class="card-tech">💻 Tecnologia: <strong>{s['tecnologia']}</strong></p>
            <div class="card-footer">
                <a href="{s['readme_caminho']}" target="_blank" class="btn-link">📄 Ver Documentação &rarr;</a>
            </div>
        </div>"""
    if not skills:
        cartoes_html = "<div style='grid-column: 1/-1; text-align: center; color: #6b7280; padding: 40px;'>Nenhuma habilidade cadastrada.</div>"

    html_completo = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Habilidades de Minas</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <nav><div class="nav-container"><div class="nav-title">🗂️ Habilidades de Minas</div><div class="nav-tag">Hub de IA</div></div></nav>
    <main>
        <div class="header-section">
            <div><div class="main-title">Seu Catálogo de Skills</div><div class="main-subtitle">Interface visual offline gerada automaticamente.</div></div>
            <div class="counter">Total: <span class="counter-num">{len(skills)}</span></div>
        </div>
        <div class="grid">{cartoes_html}</div>
    </main>
    <footer>&copy; {datetime.now().year} Habilidades de Minas.</footer>
</body>
</html>"""
    with open("INDEX.html", "w", encoding="utf-8") as f:
        f.write(html_completo)
    print("\n🖥️ Homepage Visual (INDEX.html) atualizada com sucesso!")


def menu_listar():
    limpar_tela()
    print("=== 📋 SUAS SKILLS CATALOGADAS ===")
    skills = listar_skills()
    if not skills:
        print("\nNenhuma skill cadastrada ainda.")
    else:
        print(f"{'ID':<4} | {'NOME':<25} | {'CATEGORIA':<12} | {'TECNOLOGIA':<15}\n" + "-" * 65)
        for s in skills: print(f"{s['id']:<4} | {s['nome']:<25} | {s['categoria']:<12} | {s['tecnologia']:<15}")
    input("\nPressione Enter para voltar...")


def acao_incluir():
    limpar_tela()
    print("=== 🛠️ INCLUIR NOVA SKILL ===")
    nome = input("Nome da Skill: ")
    if not nome: return
    slug = formatar_slug(nome)
    print("\nSelecione a Categoria:\n1 - frontend\n2 - backend\n3 - automations\n4 - devops")
    try:
        op = int(input("Opção: ")) - 1
        categoria = CATEGORIAS[op] if 0 <= op < len(CATEGORIAS) else "outros"
    except ValueError:
        categoria = "outros"
    tecnologia = input("\nTecnologia Principal: ") or "Geral"
    caminho_dir = os.path.join(categoria, slug)
    os.makedirs(caminho_dir, exist_ok=True)
    readme_path = os.path.join(caminho_dir, "README.md")

    conteudo = f"""---
title: "{nome.title()}"
tecnologia: "{tecnologia}"
categoria: "{categoria.title()}"
status: "Concluído"
---

# 🛠️ Skill: {slug}
- **Data de Criação:** {datetime.now().strftime("%Y-%m-%d")}

## 🎯 1. Objetivo & Contexto
- 

## 📋 2. Requisitos & Regras de Negócio
- 

## 💻 3. Código Fonte
```{tecnologia.lower()}
// Código aqui
```

## 🚀 4. Exemplo de Uso
```{tecnologia.lower()}
// Exemplo aqui
```
"""
    with open(readme_path, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"\n✅ Criada com sucesso em: {readme_path}")
    gerar_homepage_html()
    input("\nPressione Enter para continuar...")


def acao_excluir():
    limpar_tela()
    print("=== ❌ EXCLUIR SKILL ===")
    skills = listar_skills()
    if not skills:
        input("\nNenhuma skill disponível. Pressione Enter...")
        return
    for s in skills: print(f"{s['id']} - {s['nome']} [{s['categoria']}]")
    try:
        escolha = int(input("\nDigite o ID para EXCLUIR: "))
        selecionada = next((s for s in skills if s["id"] == escolha), None)
        if selecionada and input(f"Deletar '{selecionada['nome']}'? (s/n): ").lower() == 's':
            shutil.rmtree(selecionada["caminho"])
            print("\n🗑️ Removida!")
            gerar_homepage_html()
    except ValueError:
        print("\nEntrada inválida.")
    input("\nPressione Enter para continuar...")


def main():
    for cat in CATEGORIAS: os.makedirs(cat, exist_ok=True)
    gerar_homepage_html()
    while True:
        limpar_tela()
        print("=" * 41 + "\n    CENTRAL DE SKILLS - REPOSITÓRIO IA   \n" + "=" * 41)
        print(
            "1 - 📋 Listar Skills\n2 - 🛠️ Incluir Skill\n3 - ❌ Excluir Skill\n4 - 🖥️ Atualizar Homepage\n5 - 🚪 Sair\n" + "=" * 41)
        opcao = input("Opção: ")
        if opcao == "1":
            menu_listar()
        elif opcao == "2":
            acao_incluir()
        elif opcao == "3":
            acao_excluir()
        elif opcao == "4":
            gerar_homepage_html(); input("\nAtualizada! Enter...")
        elif opcao == "5":
            break


if __name__ == "__main__":
    main()
