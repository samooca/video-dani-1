# Intro "Elza, 70 anos" (Remotion) — v2

- Layout copiado de assets/referencia-quadro.jpg, sem a moldura (v1 descartada em 2026-12-08).
- Assets (somente os 4 enviados pelo Braga em 2026-12-08), em assets/:
  galho-citrico.png e flor-folhas.png (já vinham com fundo transparente; ruído de alpha <8 zerado e recortados ao conteúdo),
  fundo-creme.png e referencia-quadro.jpg (só referência). Cópias de uso em public/assets/.
- Fonte: Cormorant Garamond SemiBold Italic (instalada no Windows do usuário), números alinhados (lnum).
- Cores amostradas da referência: verde #1E4F05 (listras e fio), terracota #B5520C (texto).
- Composição IntroElza: 1080x1920, 30 fps, 180 quadros (6 s). Entra e sai pelo preto.
- Render: `npm run render` → out/intro-elza_master.mp4; frame de revisão: `npm run stills`.
- Export WhatsApp (ffmpeg): H.264 High, yuv420p (faixa TV), 30 fps, AAC silencioso, +faststart → 03_exports/revisao/intro-elza.mp4.
- Status: revisão, não aprovado.
