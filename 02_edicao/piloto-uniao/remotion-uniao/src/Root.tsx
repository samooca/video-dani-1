import React from "react";
import { Composition } from "remotion";
import { Uniao, FPS, DURATION_S, W, H } from "./Uniao";

export const RemotionRoot: React.FC = () => (
  <Composition
    id="Uniao"
    component={Uniao}
    durationInFrames={FPS * DURATION_S}
    fps={FPS}
    width={W}
    height={H}
  />
);
