---
title: "Máscaras e Validações de Inputs"
tecnologia: "JavaScript"
categoria: "Frontend"
status: "Concluído"
---

# 🛠️ Skill: mascaras-validacoes-inputs

- **Data de Criação:** 2026-08-18

---

## 🎯 1. Objetivo & Contexto
Resolve o problema comum de formulários web que recebem dados bagunçados dos usuários. Esta skill intercepta a digitação no frontend para aplicar máscaras visuais (CPF, CNPJ, Telefone) e valida de forma rígida a estrutura de e-mails para evitar envios incorretos ao backend.

## 📋 2. Requisitos & Regras de Negócio
- CPF deve ser formatado automaticamente no padrão `000.000.000-00`.
- CNPJ deve ser formatado automaticamente no padrão `00.000.000/0000-00`.
- Telefone deve aceitar 10 ou 11 dígitos, formatando dinamicamente como `(00) 00000-0000`.
- E-mail deve ser transformado forçadamente em letras minúsculas em tempo real.
- A validação de e-mail deve exigir obrigatoriamente o caractere `@`, um domínio válido e bloquear espaços.

## 💻 3. Código Fonte
```javascript
const MascarasValidaçoes = {
    // 1. MÁSCARA DE CPF (000.000.000-00)
    aplicarCPF(valor) {
        return valor
            .replace(/\D/g, '') // Remove tudo o que não é número
            .replace(/(\d{3})(\d)/, '\$1.\$2')
            .replace(/(\d{3})(\d)/, '\$1.\(2')             .replace(/(\d{3})(\d{1,2})\)/, '\$1-\$2')
            .substring(0, 14); // Limita o tamanho máximo
    },

    // 2. MÁSCARA DE CNPJ (00.000.000/0000-00)
    aplicarCNPJ(valor) {
        return valor
            .replace(/\D/g, '')
            .replace(/^(\d{2})(\d)/, '\$1.\$2')
            .replace(/^(\d{2})\.(\d{3})(\d)/, '\$1.\$2.\$3')
            .replace(/\.(\d{3})(\d)/, '.\$1/\$2')
            .replace(/(\d{4})(\d)/, '\$1-\$2')
            .substring(0, 18);
    },

    // 3. MÁSCARA DE TELEFONE ((11) 99999-9999 ou (11) 4444-4444)
    aplicarTelefone(valor) {
        let numeros = valor.replace(/\D/g, '');
        numeros = numeros.substring(0, 11);

        if (numeros.length > 10) {
            // Formato Celular de 9 dígitos: (XX) 9XXXX-XXXX
            return numeros.replace(/^(\d{2})(\d{5})(\d{4})\$/, '(\$1) \$2-\$3');
        } else if (numeros.length > 5) {
            // Formato Fixo de 8 dígitos: (XX) XXXX-XXXX
            return numeros.replace(/^(\d{2})(\d{4})(\d{0,4})\$/, '(\$1) \$2-\$3');
        } else if (numeros.length > 2) {
            return numeros.replace(/^(\d{2})(\d{0,5})\$/, '(\$1) \$2');
        } else if (numeros.length > 0) {
            return `(${numeros}`;
        }
        return '';
    },

    // 4. SANITIZAÇÃO E VALIDAÇÃO DE E-MAIL
    sanitizarEmail(valor) {
        // Força minúsculo e remove todos os espaços em branco
        return valor.toLowerCase().replace(/\s/g, '');
    },

    validarEmail(email) {
        // Expressão regular estrita para checar estrutura com @ e provedor
        const regex = /^[^\s@]+@[^\s@]+\.[^\s@]+\$/;
        return regex.test(email);
    }
};

// Exportar para uso no projeto se necessário
// export default MascarasValidaçoes;
```

## 🚀 4. Exemplo de Uso
```javascript
// Exemplo de integração nativa em elementos do formulário (HTML)

const inputCPF = document.querySelector('#cpf');
const inputEmail = document.querySelector('#email');

// Aplicando máscara ao digitar o CPF
inputCPF.addEventListener('input', (e) => {
    e.target.value = MascarasValidaçoes.aplicarCPF(e.target.value);
});

// Sanitizando e-mail ao digitar
inputEmail.addEventListener('input', (e) => {
    e.target.value = MascarasValidaçoes.sanitizarEmail(e.target.value);
});

// Validando e-mail ao perder o foco (blur)
inputEmail.addEventListener('blur', (e) => {
    const ehValido = MascarasValidaçoes.validarEmail(e.target.value);
    if (!ehValido) {
        alert('Por favor, insira um e-mail válido contendo @ e domínio.');
    }
});
```

## ⚠️ 5. Notas de Implementação & Dependências
- Feito com JavaScript puro (Vanilla), sem dependência de jQuery ou bibliotecas pesadas.
- Utiliza Regex (`replace(/\D/g, '')`) garantindo alta performance em navegadores móveis e desktop.
