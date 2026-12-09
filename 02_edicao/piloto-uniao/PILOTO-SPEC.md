# Piloto "União" — spec compartilhada (Remotion × HyperFrames)

> STATUS: **REFERÊNCIAS PROVISÓRIAS.** Os três quadros (`PROVISORIO_quadro-01/02/03.png`) são placeholders
> gerados aqui, marcados com faixa amarela "REFERÊNCIA PROVISÓRIA" e selo "PILOTO · REFS PROVISÓRIAS".
> A animação é uma proposta genérica feita **sem o handoff** (o anexo não chegou). Ajustar quando ele chegar.

- Formato: 1080×1920 (vertical), 30 fps, 11 s (330 frames), **sem áudio** (MP4 só com trilha de vídeo).
- Mesmos três quadros, mesmo timing e mesma geometria nas duas versões. Similaridade medida entre os dois MP4: SSIM 0,994.

| Tempo | Ação |
|---|---|
| 0,0–0,6 s | Quadro 01 entra (fade) e faz push-in lento 1,00→1,08 até 7 s |
| 2,5–3,1 s | Quadro 02 entra por cima (fade), push-in até 7 s |
| 5,0–5,6 s | Quadro 03 entra por cima (fade), push-in até 7 s |
| 7,0–8,0 s | Os três viram painéis 300×1000 lado a lado (gap 40 px), easing cubic in-out |
| 8,0–9,0 s | Painéis se juntam (gap 0) — a "união" |
| 8,6–9,4 s | Título "UNIÃO" sobe e aparece (cubic out) |
| 9,4–11 s | Hold |

## Estrutura
- `hyperframes-uniao/` — `index.html` (GSAP), assets em `assets/`. Render: `npx hyperframes@0.10.25 render`.
- `remotion-uniao/` — `src/Uniao.tsx`, assets em `public/`. Render: `npm install && npm run render`.
- `refs-provisorias/` — os três placeholders + `make_refs.py` que os gera.
- `out/` — MP4 renderizados.

## Trocar pelos quadros finais
Substituir os três PNG em `hyperframes-uniao/assets/` **e** `remotion-uniao/public/` mantendo os nomes
(ou renomear e trocar `src` / `QUADROS`). Depois remover o selo "PILOTO · REFS PROVISÓRIAS" nos dois.
