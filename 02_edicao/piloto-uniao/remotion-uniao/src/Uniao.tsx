/*
  PILOTO "UNIÃO" — versão Remotion
  Status: REFERÊNCIAS PROVISÓRIAS (public/PROVISORIO_quadro-0X.png).
  Para trocar pelos quadros finais: substitua os três PNG em public/ mantendo os nomes,
  ou edite QUADROS abaixo. Sem áudio. Timing idêntico à versão HyperFrames (ver ../PILOTO-SPEC.md).
*/
import React from "react";
import { AbsoluteFill, Easing, Img, interpolate, staticFile, useCurrentFrame } from "remotion";

export const FPS = 30;
export const DURATION_S = 11;
export const W = 1080;
export const H = 1920;

const PANEL_W = 300;
const PANEL_H = 1000;
const PANEL_CY = 900;
const S = PANEL_H / H; // escala do quadro no painel
const INSET = (W - PANEL_W / S) / 2; // recorte lateral em px não escalados

const QUADROS = [
  { src: "PROVISORIO_quadro-01.png", i: -1, inAt: 0.0, pushDur: 7.0 },
  { src: "PROVISORIO_quadro-02.png", i: 0, inAt: 2.5, pushDur: 4.5 },
  { src: "PROVISORIO_quadro-03.png", i: 1, inAt: 5.0, pushDur: 2.0 },
];

const inOut = Easing.inOut(Easing.cubic); // = GSAP power2.inOut
const out = Easing.out(Easing.cubic); // = GSAP power2.out
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

// interpola entre a e b no intervalo [t0, t0+dur] (segundos)
const tw = (t: number, t0: number, dur: number, a: number, b: number, easing = (x: number) => x) =>
  interpolate(t, [t0, t0 + dur], [a, b], { ...clamp, easing });

export const Uniao: React.FC = () => {
  const t = useCurrentFrame() / FPS;

  return (
    <AbsoluteFill style={{ background: "#0b0b10", fontFamily: "Inter, sans-serif" }}>
      {QUADROS.map(({ src, i, inAt, pushDur }) => {
        const opacity = tw(t, inAt, 0.6, 0, 1);
        // push-in até 7s, depois volta a 1 entre 7 e 8s
        const imgScale = t < 7 ? tw(t, inAt, pushDur, 1, 1.08) : tw(t, 7, 1, 1.08, 1, inOut);
        const k = tw(t, 7, 1, 0, 1, inOut); // vira painel
        const scale = 1 + (S - 1) * k;
        const y = (PANEL_CY - H / 2) * k;
        const inset = INSET * k;
        const x = t < 8 ? i * 340 * k : tw(t, 8, 1, i * 340, i * 300, inOut); // junta
        return (
          <div
            key={src}
            style={{
              position: "absolute",
              left: 0,
              top: 0,
              width: W,
              height: H,
              overflow: "hidden",
              opacity,
              transformOrigin: "50% 50%",
              transform: `translate(${x}px, ${y}px) scale(${scale})`,
              clipPath: `inset(0px ${inset}px 0px ${inset}px)`,
            }}
          >
            <Img
              src={staticFile(src)}
              style={{ width: "100%", height: "100%", objectFit: "cover", transform: `scale(${imgScale})` }}
            />
          </div>
        );
      })}

      <h1
        style={{
          position: "absolute",
          left: 0,
          top: 1440,
          width: W,
          margin: 0,
          textAlign: "center",
          color: "#fff",
          fontSize: 140,
          fontWeight: 700,
          letterSpacing: "0.2em",
          paddingLeft: "0.2em",
          opacity: tw(t, 8.6, 0.8, 0, 1, out),
          transform: `translateY(${tw(t, 8.6, 0.8, 40, 0, out)}px)`,
        }}
      >
        UNIÃO
      </h1>

      <div
        style={{
          position: "absolute",
          left: 40,
          top: 1680,
          padding: "12px 22px",
          borderRadius: 8,
          background: "rgba(0,0,0,0.7)",
          color: "#ffd600",
          fontSize: 30,
          fontWeight: 700,
          letterSpacing: "0.06em",
        }}
      >
        PILOTO · REFS PROVISÓRIAS
      </div>
    </AbsoluteFill>
  );
};
