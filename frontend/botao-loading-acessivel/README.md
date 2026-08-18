---
tecnologia: "React"
status: "Concluído"
---

# 🛠️ Skill: botao-loading-acessivel

- **Categoria:** frontend
- **Tecnologia:** React
- **Data de Criação:** 2026-08-18
- **Status:** [x] Concluído

---

## 🎯 1. Objetivo & Contexto
Este componente resolve o problema de botões que travam durante requisições de API (como salvar um formulário) sem dar um feedback visual ou de acessibilidade (leitor de tela) para o usuário de que o sistema está trabalhando.

## 📋 2. Requisitos & Regras de Negócio
- Deve receber uma propriedade booleana `isLoading`.
- Enquanto `isLoading` for verdadeiro, o botão deve ficar desativado (`disabled`).
- Deve incluir propriedades de acessibilidade (`aria-live` e `aria-busy`) para usuários com deficiência visual.
- Deve permitir customizar o texto normal e o texto de carregamento.

## 💻 3. Código Fonte
```tsx
import React from 'react';

interface LoadingButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  isLoading: boolean;
  loadingText?: string;
}

export const LoadingButton: React.FC<LoadingButtonProps> = ({
  children,
  isLoading,
  loadingText = "Carregando...",
  className = "",
  ...props
}) => {
  return (
    <button
      {...props}
      disabled={isLoading || props.disabled}
      aria-busy={isLoading}
      aria-live="polite"
      className={`btn-loading ${isLoading ? 'loading' : ''} ${className}`}
    >
      {isLoading ? (
        <span className="flex items-center gap-2">
          <svg className="animate-spin h-5 w-5" viewBox="0 0 24 24">
            <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none"/>
            <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z"/>
          </svg>
          {loadingText}
        </span>
      ) : (
        children
      )}
    </button>
  );
};
```

## 🚀 4. Exemplo de Uso
```tsx
import { useState } from 'react';
import { LoadingButton } from './LoadingButton';

export default function Formulario() {
  const [enviando, setEnviando] = useState(false);

  const lidarComEnvio = () => {
    setEnviando(true);
    setTimeout(() => setEnviando(false), 3000); // Simula requisição de 3 segundos
  };

  return (
    <div className="p-4">
      <LoadingButton isLoading={enviando} onClick={lidarComEnvio}>
        Salvar Alterações
      </LoadingButton>
    </div>
  );
}
```

## ⚠️ 5. Notas de Implementação & Dependências
- Ícone de carregamento construído nativamente com SVG.
- Classes CSS recomendadas baseadas no Tailwind CSS para animação (`animate-spin`).
