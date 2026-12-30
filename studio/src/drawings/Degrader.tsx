import {useCurrentFrame, useVideoConfig} from 'remotion';
import {AVIATION_AMBER, AVIATION_LINE} from '../kit/AviationGrid';
import {fontFamily} from '../theme';
import type {DrawingProps} from './index';

// SCHEMATIC, not a redraw: SR figures 11-12 are photos. The degrader sits in the strut ("strut doghouse", SR p. 17).
// Step 1: long polymer chains flow from the wing tank to the degrader.
// Step 2: the rotor spins and short pieces flow on to the engine.
// Step 3: the air-conditioning and pressurization compressors fade out of the strut.

const CHAIN = 'rgb(150,215,255)';
const STROKE = 9;

const wave = (x0: number, y0: number, x1: number, y1: number, links: number, amplitude: number, phase: number) => {
	const length = Math.hypot(x1 - x0, y1 - y0);
	const [ux, uy] = [(x1 - x0) / length, (y1 - y0) / length];
	const [nx, ny] = [-uy, ux];
	const points: string[] = [];
	for (let i = 0; i <= links * 8; i++) {
		const t = i / (links * 8);
		const w = Math.sin(t * links * 2 * Math.PI + phase) * amplitude;
		points.push(`${x0 + ux * length * t + nx * w},${y0 + uy * length * t + ny * w}`);
	}
	return points.join(' ');
};

export const Degrader = ({progress}: DrawingProps) => {
	const frame = useCurrentFrame();
	const {fps} = useVideoConfig();
	const seconds = frame / fps;
	const [chains, rotor, compressors] = [progress[0] ?? 0, progress[1] ?? 0, progress[2] ?? 0];
	const flow = (seconds * 120) % 120;
	const spin = rotor * seconds * 360 * 1.5;
	const pieces = Array.from({length: 7}, (_, i) => {
		const t = ((i / 7 + seconds * 0.35) % 1) * rotor;
		return {x: 1010 + 40 * t, y: 520 + 250 * t, opacity: rotor};
	});
	return (
		<svg width={1920} height={1080} style={{position: 'absolute'}}>
			{/* wing lower surface, swept */}
			<line x1={120} y1={330} x2={1800} y2={220} stroke={AVIATION_LINE} strokeWidth={STROKE} />
			<line x1={120} y1={280} x2={1800} y2={175} stroke={AVIATION_LINE} strokeWidth={3} />
			<text x={330} y={300} fill={AVIATION_LINE} fontSize={48} fontWeight={700} fontFamily={fontFamily}>
				WING TANK
			</text>
			{/* strut */}
			<polygon points="600,310 1150,272 1200,560 660,600" fill="none" stroke={AVIATION_LINE} strokeWidth={STROKE} />
			{/* compressors that were removed to make room (step 3 fades them) */}
			<rect x={700} y={480} width={120} height={70} fill="none" stroke={AVIATION_LINE} strokeWidth={5} strokeDasharray="14 10" opacity={1 - compressors} />
			{/* degrader */}
			<rect x={860} y={360} width={260} height={170} fill="rgba(255,179,65,0.18)" stroke={AVIATION_AMBER} strokeWidth={STROKE} />
			<g transform={`translate(990,445) rotate(${spin})`}>
				{[0, 60, 120, 180, 240, 300].map((angle) => (
					<line key={angle} x1={0} y1={0} x2={Math.cos((angle * Math.PI) / 180) * 62} y2={Math.sin((angle * Math.PI) / 180) * 62} stroke={AVIATION_AMBER} strokeWidth={7} />
				))}
				<circle r={66} fill="none" stroke={AVIATION_AMBER} strokeWidth={6} />
			</g>
			{/* engine nacelle */}
			<rect x={360} y={640} width={1240} height={300} rx={150} fill="none" stroke={AVIATION_LINE} strokeWidth={STROKE} />
			<ellipse cx={380} cy={790} rx={56} ry={134} fill="none" stroke={AVIATION_LINE} strokeWidth={STROKE} />
			<polyline points="1600,700 1720,740 1720,840 1600,880" fill="none" stroke={AVIATION_LINE} strokeWidth={STROKE} />
			{/* long chains: tank to degrader */}
			<g opacity={chains}>
				<polyline points={wave(420, 320, 860, 410, 7, 18, -flow / 20)} fill="none" stroke={CHAIN} strokeWidth={8} strokeLinecap="round" />
			</g>
			{/* short pieces: degrader to engine */}
			{pieces.map((piece, i) => (
				<line key={i} x1={piece.x} y1={piece.y} x2={piece.x + 8} y2={piece.y + 34} stroke={CHAIN} strokeWidth={8} strokeLinecap="round" opacity={piece.opacity} />
			))}
		</svg>
	);
};
