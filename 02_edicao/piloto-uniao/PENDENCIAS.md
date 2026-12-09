# Piloto "União" — o que falta e onde roda

## Depende dos três quadros finais
- Substituir os placeholders nas duas versões (mesmos arquivos nas duas).
- Resolução/proporção final: assumi 1080×1920. Se os quadros forem 16:9 ou outro formato, muda o canvas e a geometria dos painéis.
- Enquadramento: o recorte dos painéis é pelo centro do quadro; com os finais pode precisar de offset por quadro (rosto/sujeito).
- Paleta, tipografia e texto do título (hoje Inter Bold, "UNIÃO").
- Remover o selo de provisório.

## Depende do handoff (ainda não recebido)
- Duração, ritmo, transições e conceito da "união" — tudo aqui é proposta genérica.
- Qualquer requisito de setup, versões ou pastas que o handoff defina.

## Só roda no PC do Braga
- ComfyUI e os modelos/workflow-base para gerar os quadros finais (não tenho acesso à máquina; este projeto não suporta dispositivos confiáveis).
- Pastas locais citadas no handoff (`05_comfyui/...`), que não estão no repositório.

## Roda em qualquer máquina (inclusive aqui)
- Render das duas versões: Node 18+, ffmpeg e Chrome/Chromium. HyperFrames baixa via `npx`; Remotion via `npm install`.
- Nenhuma credencial necessária. Nada foi publicado nem enviado ao GitHub.
