import React, { useEffect, useState } from "react";
import {
  AbsoluteFill,
  Easing,
  Img,
  cancelRender,
  continueRender,
  delayRender,
  interpolate,
  staticFile,
  useCurrentFrame,
} from "remotion";

// Layout copiado de assets/referencia-quadro.jpg, sem a moldura de madeira.
export const W = 1080;
export const H = 1920;
export const FPS = 30;
export const DURATION_FRAMES = 6 * FPS; // 6 s

// Cores amostradas da referência
const VERDE = "#1E4F05"; // listras e fio
const TERRACOTA = "#B5520C"; // texto

// Geometria (proporções medidas na referência vertical)
const STRIPE_H = 108; // altura das faixas de listras
const STRIPE_X0 = 27.5; // primeira listra verde
const STRIPE_PERIOD = 121.94;
const STRIPE_W = 63;
const STRIPE_COUNT = 9;
const FIO = { x: 29, y: 127, w: 1052 - 29, h: 1796 - 127, stroke: 4.5 };

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const easeOut = Easing.bezier(0.22, 1, 0.36, 1);
const easeInOut = Easing.bezier(0.65, 0, 0.35, 1);

const useFont = () => {
  const [handle] = useState(() => delayRender("Carregando Cormorant Garamond SemiBold Italic"));
  useEffect(() => {
    const face = new FontFace("CormorantIntro", `url(${staticFile("fonts/CormorantGaramond-SemiBoldItalic.ttf")})`, {
      style: "italic",
      weight: "600",
    });
    face
      .load()
      .then((f) => {
        document.fonts.add(f);
        continueRender(handle);
      })
      .catch((err) => cancelRender(err));
  }, [handle]);
};

const Stripes: React.FC<{ y: number }> = ({ y }) => (
  <div style={{ position: "absolute", left: 0, top: y, width: W, height: STRIPE_H }}>
    {new Array(STRIPE_COUNT).fill(0).map((_, i) => (
      <div
        key={i}
        style={{
          position: "absolute",
          left: STRIPE_X0 + i * STRIPE_PERIOD,
          top: 0,
          width: STRIPE_W,
          height: STRIPE_H,
          background: VERDE,
        }}
      />
    ))}
  </div>
);

export const IntroElza: React.FC = () => {
  useFont();
  const frame = useCurrentFrame();
  const t = frame / FPS;

  // 0–0,5 s: fundo creme aparece (vindo do preto) | 5,5–6 s: fade out
  const fadeIn = interpolate(t, [0, 0.5], [1, 0], { ...clamp, easing: easeInOut });
  const fadeOut = interpolate(frame, [DURATION_FRAMES - 15, DURATION_FRAMES - 1], [0, 1], {
    ...clamp,
    easing: easeInOut,
  });

  // 0,3–1,2 s: listras deslizam; fio se desenha
  const stripes = interpolate(t, [0.3, 1.2], [0, 1], { ...clamp, easing: easeOut });
  const fio = interpolate(t, [0.3, 1.2], [0, 1], { ...clamp, easing: easeInOut });
  const perimeter = 2 * (FIO.w + FIO.h);

  // 0,8–2 s: galho e flor entram (fade + escala 0,9 → 1), depois balanço sutil
  const orn = interpolate(t, [0.8, 2], [0, 1], { ...clamp, easing: easeOut });
  const ornScale = 0.9 + 0.1 * orn;
  const swayGalho = Math.sin(t * 1.6) * 0.9 * orn;
  const swayFlor = Math.sin(t * 1.4 + 1.2) * 1.1 * orn;

  // 1,5–3 s: "Elza," e, logo depois, "70 anos"
  const nome = interpolate(t, [1.5, 2.4], [0, 1], { ...clamp, easing: easeOut });
  const idade = interpolate(t, [2.0, 3.0], [0, 1], { ...clamp, easing: easeOut });

  const texto: React.CSSProperties = {
    fontFamily: "CormorantIntro, 'Cormorant Garamond', Georgia, serif",
    fontStyle: "italic",
    fontWeight: 600,
    color: TERRACOTA,
    lineHeight: 1,
    textAlign: "center",
    fontVariantNumeric: "lining-nums",
    fontFeatureSettings: "\"lnum\" 1",
  };

  return (
    <AbsoluteFill style={{ backgroundColor: "#FCF0DB" }}>
      <Img src={staticFile("assets/fundo-creme.png")} style={{ position: "absolute", width: W, height: H }} />

      {/* Fio fino verde (retângulo interno) */}
      <svg width={W} height={H} style={{ position: "absolute" }}>
        <rect
          x={FIO.x}
          y={FIO.y}
          width={FIO.w}
          height={FIO.h}
          fill="none"
          stroke={VERDE}
          strokeWidth={FIO.stroke}
          strokeDasharray={perimeter}
          strokeDashoffset={perimeter * (1 - fio)}
        />
      </svg>

      {/* Faixas de listras: topo desce, base sobe */}
      <Stripes y={-STRIPE_H * (1 - stripes)} />
      <Stripes y={H - STRIPE_H + STRIPE_H * (1 - stripes)} />

      {/* Texto central */}
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", flexDirection: "column" }}>
        <div
          style={{
            ...texto,
            fontSize: 270,
            opacity: nome,
            transform: `translateY(${(1 - nome) * 40}px)`,
            marginTop: 40,
          }}
        >
          Elza,
        </div>
        <div
          style={{
            ...texto,
            fontSize: 118,
            marginTop: 30,
            opacity: idade,
            transform: `translateY(${(1 - idade) * 30}px)`,
          }}
        >
          70 anos
        </div>
      </AbsoluteFill>

      {/* Galho cítrico: canto superior esquerdo, sobre o fio */}
      <Img
        src={staticFile("assets/galho-citrico.png")}
        style={{
          position: "absolute",
          left: 22,
          top: 70,
          width: 500,
          opacity: orn,
          transformOrigin: "20% 30%",
          transform: `scale(${ornScale}) rotate(${swayGalho}deg)`,
        }}
      />

      {/* Flor com folhas: canto inferior direito, sobre a faixa de baixo */}
      <Img
        src={staticFile("assets/flor-folhas.png")}
        style={{
          position: "absolute",
          right: 18,
          bottom: 40,
          width: 420,
          opacity: orn,
          transformOrigin: "85% 80%",
          transform: `scale(${ornScale}) rotate(${swayFlor}deg)`,
        }}
      />

      <AbsoluteFill style={{ backgroundColor: "#000", opacity: Math.max(fadeIn, fadeOut) }} />
    </AbsoluteFill>
  );
};
