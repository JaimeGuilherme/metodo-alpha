# Método Alpha

Repositório do **Método Alpha**, do Professor Jaime. Reúne o planejamento pedagógico, o conteúdo dos cursos e o código dos apps.

Foco inicial: **Idiomas** (Inglês A1–C2, depois Espanhol e Japonês). Estrutura já preparada para **ENEM** e **Tópicos Especiais** (ITA/IME, Olimpíadas, provas no exterior).

## Estrutura

```
metodo-alpha/
├── docs/                 # Planejamento e arquitetura
│   └── grades/           # Grades curriculares por área
│       ├── idiomas/
│       ├── enem/
│       └── especiais/
├── apps/                 # Código dos aplicativos
│   ├── landing/          # Página de vendas
│   └── leitor/           # App de estudo (PWA)
├── content/              # Conteúdo dos cursos (JSON/Markdown), sem código
│   ├── idiomas/
│   │   ├── ingles/a1/
│   │   ├── espanhol/a1/
│   │   └── japones/n5/
│   ├── enem/
│   └── especiais/
└── tools/                # Scripts de apoio (validação, geração, exportação)
```

| Pasta      | Papel |
|------------|-------|
| `docs/`    | Arquitetura e grades curriculares. Fonte da verdade do que será produzido. |
| `apps/`    | Código. Cada app é independente e lê o conteúdo de `content/`. |
| `content/` | Pacotes de conteúdo por área, curso e nível. Nenhum conteúdo fica fixo no código. |
| `tools/`   | Utilitários que validam ou transformam o conteúdo. |

## Fluxo de trabalho

1. **Planejar** em `docs/grades/<área>/` (o que cada nível cobre).
2. **Produzir** o conteúdo em `content/<área>/<curso>/<nível>/`.
3. **Validar** com os scripts de `tools/`.
4. **Consumir** nos apps de `apps/`, que nunca embutem conteúdo próprio.

Conteúdo e código evoluem separadamente: um novo curso ou nível entra só em `content/`, sem alterar os apps.

## Convenções

- Pastas e arquivos em minúsculas, com hífen (`ingles/a1`, `japones/n5`).
- Pastas vazias levam `.gitkeep` até receberem conteúdo.
- Arquivos `.zip` são ignorados pelo Git. Descompacte antes de versionar.
