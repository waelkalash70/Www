import React from 'react';
import { Composition } from 'remotion';
import { Short, shortSchema } from './Short';
import vo from '../public/vo.json';
// vo.json: {dur, words:[{w,s,e}]} – gleiches Format wie parabel/vo/*.json (ElevenLabs-Wortzeiten)
export const Root: React.FC = () => (
  <Composition id="Short" component={Short} width={1080} height={1920} fps={30}
    durationInFrames={Math.ceil((vo as any).dur * 30)}
    defaultProps={{ words: (vo as any).words, audio: null as string | null, title: 'IN DIESER STADT …' }} />
);
export { shortSchema };
