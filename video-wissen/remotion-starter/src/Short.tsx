import React from 'react';
import { AbsoluteFill, Audio, staticFile, useCurrentFrame, useVideoConfig, interpolate, spring } from 'remotion';
export const shortSchema = null;
type W = { w: string; s: number; e: number };
// Wörter in Untertitel-Häppchen (max 3 Wörter / Satzende)
const chunk = (ws: W[]) => { const out: W[][] = []; let cur: W[] = [];
  ws.forEach((w) => { cur.push(w); if (cur.length >= 3 || /[.!?…:,]$/.test(w.w.replace(/[“”„"]/g, ''))) { out.push(cur); cur = []; } });
  if (cur.length) out.push(cur); return out; };
export const Short: React.FC<{ words: W[]; audio: string | null; title: string }> = ({ words, audio, title }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig(); const t = f / fps;
  const chunks = chunk(words); const c = chunks.find((ch) => t >= ch[0].s - 0.05 && t < ch[ch.length - 1].e + 0.25);
  const zoom = interpolate(f, [0, 300], [1, 1.08], { extrapolateRight: 'clamp' });
  return (
    <AbsoluteFill style={{ background: 'linear-gradient(#1b2330,#3a4656)', fontFamily: 'sans-serif' }}>
      <AbsoluteFill style={{ transform: `scale(${zoom})`, justifyContent: 'center', alignItems: 'center' }}>
        <div style={{ color: '#fff', fontSize: 90, fontWeight: 800, opacity: interpolate(f, [0, 15], [0, 1]) }}>{title}</div>
      </AbsoluteFill>
      {c && (
        <AbsoluteFill style={{ top: 1250, height: 300, justifyContent: 'center', alignItems: 'center', flexDirection: 'row', gap: 22 }}>
          {c.map((w, i) => { const on = t >= w.s; const pop = spring({ frame: f - Math.round(w.s * fps), fps, config: { damping: 12 } });
            return <span key={i} style={{ fontSize: 84, fontWeight: 900, color: on ? '#ffd23f' : '#fff', WebkitTextStroke: '10px #000', paintOrder: 'stroke', transform: `scale(${on ? 0.9 + 0.1 * pop : 0.9})` }}>{w.w}</span>; })}
        </AbsoluteFill>
      )}
      {audio && <Audio src={staticFile(audio)} />}
    </AbsoluteFill>
  );
};
