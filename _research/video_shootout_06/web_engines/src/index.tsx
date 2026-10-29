import React from "react";
import { Composition, registerRoot } from "remotion";
import { Combo01RemotionKaTeX } from "./Combo01RemotionKaTeX";
import { Combo02RemotionThree } from "./Combo02RemotionThree";
import { Combo04GSAPD3 } from "./Combo04GSAPD3";
import { Director01AnamorphicCinema } from "./Director01AnamorphicCinema";
import { Director02ThreeCyberOdyssey } from "./Director02ThreeCyberOdyssey";
import { Director04GSAPNeoBrutalist } from "./Director04GSAPNeoBrutalist";
import { Director11SketchbookInkPop } from "./Director11SketchbookInkPop";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition
        id="Combo01"
        component={Combo01RemotionKaTeX}
        durationInFrames={1800}
        fps={60}
        width={1920}
        height={1080}
      />
      <Composition
        id="Combo02"
        component={Combo02RemotionThree}
        durationInFrames={1800}
        fps={60}
        width={1920}
        height={1080}
      />
      <Composition
        id="Combo04"
        component={Combo04GSAPD3}
        durationInFrames={1800}
        fps={60}
        width={1920}
        height={1080}
      />
      <Composition
        id="Director01"
        component={Director01AnamorphicCinema}
        durationInFrames={1800}
        fps={60}
        width={1920}
        height={1080}
      />
      <Composition
        id="Director02"
        component={Director02ThreeCyberOdyssey}
        durationInFrames={1800}
        fps={60}
        width={1920}
        height={1080}
      />
      <Composition
        id="Director04"
        component={Director04GSAPNeoBrutalist}
        durationInFrames={1800}
        fps={60}
        width={1920}
        height={1080}
      />
      <Composition
        id="Director11"
        component={Director11SketchbookInkPop}
        durationInFrames={1800}
        fps={60}
        width={1920}
        height={1080}
      />
    </>
  );
};

registerRoot(RemotionRoot);
