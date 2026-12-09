# Registro de Testes — Versões Alternativas H3 R2V (“Elza, 70 anos”)

> **Natureza do material:** Todos os arquivos abaixo são **material demonstrativo** para proposta visual à Dani Eventos. Não representam material real da família nem entregas aprovadas.
> **Instância ComfyUI validada:** `C:\Users\samoo\ComfyUI-Installs\Comfyui0826` (`http://127.0.0.1:8188`, ComfyUI `0.47.3`, RTX 4090 24 GB).
> **Pesos utilizados (sem downloads externos):**
> - UNET: `minimax_h3_ref2va_pruned_int8_convrot.safetensors`
> - Text Encoder: `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` (`type=minimax`)
> - Video VAE: `minimax_h3_video_vae_int8_convrot.safetensors` (`audio_vae` omitido)
> - LoRA: `minimax_h3_ref2v_turbo_8step_v1.0_768p_comfyui_bf16.safetensors` (`strength_model=1.0`)

## Tabela de Versões e Validação

| Teste | Peça / Versão | Fonte (MP4 + Âncoras) | Workflow | Seed | Resolução / FPS / Duração | Áudio | Tipografia | Estado | Arquivo de Saída |
|---|---|---|---|---:|---|---|---|---|---|
| 1 | `encerramento_2` `v001` | `encerramento_2.mp4` + `q060`, `q118` | `workflows/encerramento_2_h3_r2v_v001.json` | `702001` | `576×1024` / `24 fps` / `5,00 s` (`120f`) | Ausente | H3 direto (íntegra) | `em_revisao` | `03_exports/revisao/h3_alternativas/elza_demo_encerramento_2_h3_v001.mp4` |
| 2 | `encerramento_1` `v001` | `encerramento_1.mp4` + `q000`, `q118` | `workflows/encerramento_1_h3_r2v_v001.json` | `701001` | `576×1024` / `24 fps` / `5,00 s` (`120f`) | Ausente | H3 direto (pendente) | `aguardando_feedback_t1` | `03_exports/revisao/h3_alternativas/elza_demo_encerramento_1_h3_v001.mp4` |
| 3 | `entrada_2` `v001` | `entrada_2.mp4` + `q000`, `q028` | `workflows/entrada_2_h3_r2v_v001.json` | `703001` | `576×1024` / `24 fps` / `5,00 s` (`120f`) | Ausente | H3 direto (pendente) | `aguardando_feedback_t1` | `03_exports/revisao/h3_alternativas/elza_demo_entrada_2_h3_v001.mp4` |
| 4 | `entrada_1` `v001` | `entrada_1.mp4` + `q000`, `q018` | `workflows/entrada_1_h3_r2v_v001.json` | `704001` | `576×1024` / `24 fps` / `5,00 s` (`120f`) | Ausente | H3 direto (pendente) | `aguardando_feedback_t1` | `03_exports/revisao/h3_alternativas/elza_demo_entrada_1_h3_v001.mp4` |

---

## Notas e Defeitos por Teste

### Teste 1 — `encerramento_2` `v001`
- **Prompt:** *(ver `workflows/encerramento_2_h3_r2v_v001.json`, nó 8)*
- **Parâmetros:** `576×1024` (9:16), `length=124` → `120` quadros (`5,00 s` @ `24 fps`), `steps=8`, `res_multistep`, `beta`, `BasicGuider` (CFG `1.0`), `ref_image_size=match`, `seed=702001`, tempo de render `195,6 s` na RTX 4090.
- **Validação técnica (`ffprobe`):** H.264, `576×1024`, `24/1 fps`, `120` quadros, `5.000000 s`, `1,47 MB` (`2,36 Mbps`), **0 streams de áudio** — OK.
- **Validação visual (9 quadros-chave `f000..f119`):**
  - Continuidade suave sem saltos ou flicker; paleta escura/ouro-bronze e flores de laranjeira preservadas; grafia `"Amor"` e ornamentos totalmente íntegros e legíveis (sem deformação tipográfica).
- **Defeitos / pontos de melhoria observados:**
  1. **Variação criativa muito baixa (quase réplica da referência):** o uso conjunto do vídeo completo `<Video 1>` + 2 âncoras + prompt muito aderente fez o H3 reproduzir quase a mesma coreografia e guirlanda final de `encerramento_2.mp4`.
  2. **Leve banding 8-bit** no gradiente radial do fundo grafite escuro.
  3. **Maciez esperada da resolução de teste (`576×1024`)** nos detalhes finos das pétalas e filigranas.
  4. **Pequena sobreposição transitória** de flor sobre o ornamento superior (`f060`) e rastro sutil sobre `"Amor"` (`f030`–`f045`), sem comprometer a leitura.
- **Estado:** `em_revisao` — pausado aguardando feedback do usuário antes de refinar ou avançar para o Teste 2 (`encerramento_1`).
