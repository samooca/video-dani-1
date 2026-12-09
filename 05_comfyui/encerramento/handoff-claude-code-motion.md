# Claude Code | Dona Elza 70 anos — piloto de motion

Abra o Claude Code local no Windows em:
C:\IA-LAB\projects\BragaStudio\clientes\dani_eventos\videos

## Contexto e limites
- Cartelas finais de seis depoimentos verticais. Uma única palavra por pessoa, sem “Meu desejo”. “Parabéns, Elza!” é o encerramento geral, não entra neste piloto.
- Leia AGENTS.md, ../AGENTS.md e ../DESIGN_CONTEXT.md. Consulte ../assets/03_direcao_de_arte.png e os assets do vídeo. Siga a regra de apresentar plano curto e aguardar autorização antes de alterar arquivos. Não mexa na landing, nos originais, na instalação do ComfyUI ou no workflow-base. Não envie mídia familiar para serviços externos.
- Comece só por **Vanderlei · irmão · Canção da América · União**. Os demais são Dani · filha · Como É Grande o Meu Amor por Você · Amor; Marco · filho · mesma faixa · Saúde; Isabella · neta · O Caderno · Paz; Lívia · neta · O Caderno · Alegria; Reynaldo · irmão · Canção da América · Encanto. No arquivo consta reinaldo, mas na tela use Reynaldo.
- Fontes locais: 01_midia/originais/vanderlei_cancao-da-america_uniao.mp4 e 01_midia/audio/cancao-da-america_marcos-ariel.mp3. Não precisará importá-los para renderizar a cartela isolada.
- Comparativo H3: 05_comfyui/encerramento/dona-elza-uniao-h3-teste.json, já separado do base, aceitando 2 imagens; 576 × 1024, 24 fps, 5 s, sem áudio. Este fluxo foi checado estruturalmente, mas ainda não foi renderizado.
- Procure 01_midia/assets/fundo e 01_midia/assets/florais. O piloto H3 espera 01-fundo-floral.png e 02-uniao-final.png; não presuma que já existam. Se faltarem, faça primeiro storyboard com placeholders rotulados, sem alterar as referências originais. Só troque por arte aprovada quando estiver disponível.

## Setup local
1. Confira claude, Node (HyperFrames: 22.19+), npm, ffmpeg e ffprobe. Liste os plugins/MCPs e as skills existentes; não reinstale nem duplique.
2. Prefira os plugins oficiais para o Claude Code, com instalação limitada ao projeto (verifique a flag --scope project em claude plugin install --help). Adicione o marketplace quando necessário, sem habilitar atualização automática. Se não houver escopo de projeto suportado, use skills standalone localmente em vez de instalar globalmente.
   - Remotion: claude plugin marketplace add remotion-dev/claude-code-plugin; depois claude plugin install remotion@remotion --scope project. Alternativa: npx skills add remotion-dev/skills, selecionando Claude Code e instalação no projeto, sem -g. Use remotion-create, remotion-markup e remotion-render conforme o inventário.
   - HyperFrames: claude plugin marketplace add heygen-com/hyperframes; depois claude plugin install hyperframes@hyperframes --scope project. Alternativa: npx skills add heygen-com/hyperframes --skill hyperframes --skill hyperframes-cli, em escopo de projeto. Use o launcher do plugin se optar pelo plugin. Confirme com claude plugin details hyperframes e recarregue a sessão se necessário.
3. MCP oficial do Remotion, opcional para docs/skills: claude mcp add --scope local --transport http remotion https://remotion.dev/mcp. Use apenas se agregar ao plugin e se não houver entrada equivalente. Confira com claude mcp list. Não envie imagens, clipes ou nomes de membros da família para o servidor de docs. HyperFrames pode produzir o piloto com plugin/skills e CLI local; não instale servidor MCP de terceiros só para cumprir lista. Registre, no fim, o que foi realmente instalado, detectado ou dispensado.
4. Referências oficiais:
   - https://www.remotion.dev/docs/agents/claude-code-plugin
   - https://www.remotion.dev/docs/agents/skills
   - https://www.remotion.dev/docs/agents/mcp
   - https://github.com/heygen-com/hyperframes/blob/main/docs/guides/plugins.mdx

## Piloto A/B • a mesma direção de arte em dois motores
- Isole os testes em 06_motion/remotion e 06_motion/hyperframes, sem alterar dependências da landing. Reaproveite os mesmos vetores e referências para comparar. Saídas novas em 03_exports/revisao.
- Composição: 1080 × 1920, 24 fps, 120 quadros, MP4 H.264 sem áudio. Fundo marfim #F8F3E9, marrom #32251E, dourado envelhecido #C4A36D; floral preservado nas bordas. Use uma única fonte editorial aprovada para as palavras; fixe a fonte ou converta letras em contornos SVG locais depois de acertar o espaçamento. Mantenha a grafia “União” com o til íntegro e animável.
- Storyboard: quadro 0 (fundo/floral, sem texto), quadro 43 (~1,8 s: traçado em progresso), quadro 90 (~3,75 s: composição final estável). Exporte três PNGs do piloto para revisão; deixe o quadro inicial e final fáceis de usar como referências no H3. O intermediário é storyboard, não pressupõe uma terceira entrada já conectada.
- Movimento: 0–0,6 s fundo; 0,6–2,1 s letras reveladas em cascata por stroke e máscaras de traçado, com til e pingo do i animados separadamente; 2,1–3,1 s transição do contorno para preenchimento e um único brilho curto; 3,1–5,0 s palavra parada para leitura. Sem fade como efeito principal, sem partículas em excesso, neon, zoom brusco ou troca de câmera.
- Remotion: composição parametrizada por palavra, tempo e paleta; derive o movimento do frame (useCurrentFrame), não de timers. HyperFrames: HTML/SVG e timeline GSAP sincronizada ao render, sem aleatoriedade dependente de relógio. Não precisa usar os dois motores no vídeo final.
- SFX, locução e trilha ficam separados. Use FFmpeg/ffprobe para conferir tamanho, fps, duração, 120 quadros e ausência de fluxo de áudio; use CapCut para montagem/áudio depois. Não toque no depoimento original.
- Compare os dois previews nos três quadros e no playback: grafia, til, traçado, estabilidade e consistência visual. Entregue uniao-remotion-teste.mp4 e uniao-hyperframes-teste.mp4, ou diga exatamente o que impediu um deles. Só replique para as outras cinco palavras depois da validação do piloto.
