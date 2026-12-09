import React from "react";
import { Composition } from "remotion";
import { IntroElza, FPS, DURATION_FRAMES, W, H } from "./IntroElza";

export const RemotionRoot: React.FC = () => (
  <Composition
    id="IntroElza"
    component={IntroElza}
    durationInFrames={DURATION_FRAMES}
    fps={FPS}
    width={W}
    height={H}
  />
);
