---
tecnologia: "Python"
status: "Concluído"
---

# 🛠️ Skill: formatador-markdown-ia

- **Categoria:** automations
- **Tecnologia:** Python
- **Data de Criação:** 2026-08-18
- **Status:** [x] Concluído

---

## 🎯 1. Objetivo & Contexto
Esta skill resolve o problema de textos e códigos mal formatados ao copiar e colar do Claude ou de outras IAs. Ela limpa quebras de linhas duplas, padroniza os títulos e garante que os blocos de código sigam a estrutura correta antes de salvar no repositório.

## 📋 2. Requisitos & Regras de Negócio
- Deve receber um arquivo `.md` ou um bloco de texto.
- Deve remover espaços em branco desnecessários no final das linhas.
- Deve garantir que haja exatamente uma linha em branco antes e depois de cada bloco de código (```).
- Não pode alterar o conteúdo interno dos códigos ou textos do usuário.

## 💻 3. Código Fonte
```python
import re

def formatar_markdown_ia(texto_original: str) -> str:
    # 1. Remove espaços em branco no final de cada linha
    linhas = [linha.rstrip() for i, linha in enumerate(texto_original.splitlines())]
    texto_limpo = "\n".join(linhas)
    
    # 2. Padroniza o espaçamento ao redor dos blocos de código (```)
    # Remove múltiplas linhas em branco antes/depois e deixa exatamente uma
    texto_formatado = re.sub(r'\n*\s*```', r'\n\n```', texto_limpo)
    
    # 3. Corrige espaçamentos duplicados em excesso no arquivo
    texto_final = re.sub(r'\n{3,}', '\n\n', texto_formatado)
    
    return texto_final.strip()

# Exemplo de execução local
if __name__ == "__main__":
    texto_teste = "Texto com muito espaço...   \n\n\n```python\nprint('Olá')\n```"
    print(formatar_markdown_ia(texto_teste))
```

## 🚀 4. Exemplo de Uso

python
from formatador import formatar_markdown_ia

texto_do_chat_ia = """
Aqui está o código:

javascript
console.log("teste");
   Texto final com espaços invisíveis no fim da linha.   
"""

texto_pronto_para_salvar = formatar_markdown_ia(texto_do_chat_ia)
print(texto_pronto_para_salvar)
```

## ⚠️ 5. Notas de Implementação & Dependências
- Utiliza apenas a biblioteca nativa `re` (Expressões Regulares) do Python.
- Pode ser integrado facilmente a um script de automação de commits no futuro.
