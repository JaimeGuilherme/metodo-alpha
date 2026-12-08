# Método Alpha — Espanhol, Nível Básico (A1)

Entrega: **T00 (Comece por Aqui) + T1 (Primeros Contactos, 5 lições) + T2 (Personas y Objetos, 6 lições) + T3 (La Casa y la Ciudad, 5 lições) + T4 (Rutina y Tiempo, 7 lições) + T5 (Verbos Irregulares en Acción, 6 lições) + T6 (Comida y Compras, 5 lições) + T7 (Gustos y Tiempo Libre, 5 lições) + T8 (Describir y Sentir, 5 lições) + T9 (Planes y Proyectos, 5 lições) + T10 (Reta Final A1) + Exame de Progressão (`exams/progression/basico.json`) + 2 Simulados no formato do DELE A1 (`exams/mock/dele-a1-1.json`, `dele-a1-2.json`, com 52 figuras SVG)**: o Nível A1 completo. A grade completa e as decisões aprovadas estão em `GRADE-ES-A1.md`, no Projeto.

## Comandos
```
npm install
npm run build            # src/ → content/es + _producao/
npm run validate         # validador estrito: meta 0 erros e 0 avisos
npm run test:validator   # 265 erros injetados, um por vez: todos precisam ser acusados
npm run typecheck
```

## Pastas
- `src/lessons/*.py`: fontes das lições (texto, frases, diálogos, exercícios e as formas gramaticais ensinadas em `FORMS`).
- `src/common.py`: ajudantes e elenco fixo. `src/build.py`: gera tudo.
- `src/exam_content.py`: textos e diálogos próprios do Exame de Progressão. `src/mock_content.py`: conteúdo dos 2 Simulados no formato do DELE A1. `src/figures.py`: as figuras SVG dos Simulados, desenhadas por código.
- `content/es/exams/`: Exame de Progressão (`progression/basico.json`) e Simulados (`mock/dele-a1-N.json` + `mock/figures/*.svg`).
- `content/es/lessons/basico/`: lições no schema v3, prontas para o pacote `es-pt`.
- `_producao/manifest-es-pt.json`: rascunho do manifesto completo (6 Níveis; só o Básico tem conteúdo).
- `_producao/series-basico.json`, `tracks-es.json`, `exam-entry-basico.json`, `mock-entries-es.json`, `manifest-es-config.json`: partes do manifesto para a integração.
- `_producao/registro-a1.json`: registro global do vocabulário (unicidade, formas flexionadas, base).
- `_producao/lexico-a1.json`: formas gramaticais por lição + nomes próprios. O validador só aceita, em espanhol, palavras já ensinadas até a lição.
- `tools/schema.ts`: espelho do schema v3 (`claude/language-pack.ts`). `tools/validate.ts`: validador. `tools/test-validator.ts`: teste negativo.

## Integração no monorepo (o A1 está completo)
1. Copiar `content/es/` para `content/es/` do monorepo e criar o flavor `es` em `apps/learn`.
2. Usar `_producao/manifest-es-pt.json` como manifesto `es-pt` (versão 0.1.0).
3. Levar para o `content-cli` as regras de `tools/validate.ts` (léxico por lição, portunhol, gênero, ¿? ¡!, Anki, trilha falsos-amigos, IPA, Exame materializado e Simulados: formato oficial do DELE A1, figuras SVG e ineditismo).
4. Rodar `pnpm content:validate --strict`, `pnpm -r test` e `pnpm build`.
