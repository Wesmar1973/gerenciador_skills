import os
import shutil
from datetime import datetime

# Configuração de categorias permitidas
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
                    tech = "Não informada"
                    if os.path.exists(readme_path):
                        with open(readme_path, "r", encoding="utf-8") as f:
                            for linha in f:
                                if "- **Tecnologia:**" in linha:
                                    tech = linha.split("- **Tecnologia:**")[-1].strip()
                                    break
                    skills_encontradas.append({
                        "id": id_atual,
                        "nome": pasta,
                        "categoria": cat,
                        "tecnologia": tech,
                        "caminho": caminho_pasta
                    })
                    id_atual += 1
    return skills_encontradas


def menu_listar():
    limpar_tela()
    print("=== 📋 SUAS SKILLS CATALOGADAS ===")
    skills = listar_skills()
    if not skills:
        print("\nNenhuma skill cadastrada ainda.")
    else:
        print(f"{'ID':<4} | {'NOME':<25} | {'CATEGORIA':<12} | {'TECNOLOGIA':<15}")
        print("-" * 65)
        for s in skills:
            print(f"{s['id']:<4} | {s['nome']:<25} | {s['categoria']:<12} | {s['tecnologia']:<15}")
    print("\nPressione Enter para voltar...")
    input()


def acao_incluir():
    limpar_tela()
    print("=== 🛠️ INCLUIR NOVA SKILL ===")
    nome = input("Nome da Skill: ")
    if not nome: return

    slug = formatar_slug(nome)

    print("\nSelecione a Categoria:")
    for idx, cat in enumerate(CATEGORIAS, 1):
        print(f"{idx} - {cat}")

    try:
        op = int(input("Opção: ")) - 1
        categoria = CATEGORIAS[op] if 0 <= op < len(CATEGORIAS) else "outros"
    except ValueError:
        categoria = "outros"

    tecnologia = input("\nTecnologia Principal (Ex: React, Node, Python): ") or "Geral"

    caminho_dir = os.path.join(categoria, slug)
    os.makedirs(caminho_dir, exist_ok=True)

    readme_path = os.path.join(caminho_dir, "README.md")
    data_atual = datetime.now().strftime("%Y-%m-%d")

    conteudo = f"""# 🛠️ Skill: {slug}

- **Categoria:** {categoria}
- **Tecnologia:** {tecnologia}
- **Data de Criação:** {data_atual}
- **Status:** [ ] Em Planejamento | [ ] Em Desenvolvimento | [ ] Concluído

---

## 🎯 1. Objetivo & Contexto (Preencha ANTES de ir para a IA)
- 

## 📋 2. Requisitos & Regras de Negócio (Preencha ANTES de ir para a IA)
- 

## 💻 3. Código Fonte (A IA vai gerar isto)
```{tecnologia.lower()}
// Cole o código final gerado pelo Claude aqui dentro
```

## 🚀 4. Exemplo de Uso (A IA vai gerar isto)
```{tecnologia.lower()}
// Cole o exemplo prático de uso aqui dentro
```

## ⚠️ 5. Notas de Implementação & Dependências
- Nenhuma dependência externa informada.
"""
    with open(readme_path, "w", encoding="utf-8") as f:
        f.write(conteudo)

    print(f"\n✅ Criada com sucesso em: {readme_path}")
    input("\nPressione Enter para continuar...")


def acao_excluir():
    limpar_tela()
    print("=== ❌ EXCLUIR SKILL ===")
    skills = listar_skills()
    if not skills:
        print("\nNenhuma skill disponível para exclusão.")
        input("\nPressione Enter para voltar...")
        return

    for s in skills:
        print(f"{s['id']} - {s['nome']} [{s['categoria']}]")

    try:
        escolha = int(input("\nDigite o ID da skill que deseja EXCLUIR permanentemente: "))
        selecionada = next((s for s in skills if s["id"] == escolha), None)

        if selecionada:
            confirmar = input(f"Tem certeza que deseja deletar '{selecionada['nome']}'? (s/n): ")
            if confirmar.lower() == 's':
                shutil.rmtree(selecionada["caminho"])
                print("\n🗑️ Skill removida com sucesso!")
            else:
                print("\nOperação cancelada.")
        else:
            print("\nID inválido.")
    except ValueError:
        print("\nEntrada inválida.")
    input("\nPressione Enter para continuar...")


def main():
    # Garante que as pastas raiz existam
    for cat in CATEGORIAS:
        os.makedirs(cat, exist_ok=True)

    while True:
        limpar_tela()
        print("=========================================")
        print("    CENTRAL DE SKILLS - REPOSITÓRIO IA   ")
        print("=========================================")
        print("1 - 📋 Listar todas as Skills")
        print("2 - 🛠️ Incluir nova Skill")
        print("3 - ❌ Excluir uma Skill")
        print("4 - 🚪 Sair")
        print("=========================================")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            menu_listar()
        elif opcao == "2":
            acao_incluir()
        elif opcao == "3":
            acao_excluir()
        elif opcao == "4":
            break


if __name__ == "__main__":
    main()
