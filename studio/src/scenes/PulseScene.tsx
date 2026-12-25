import {AbsoluteFill} from 'remotion';
import {useSecondsSinceCue} from '../cues';
import type {PulseSpec} from '../episode';
import {EVIDENCE_COLOUR} from '../theme';

const BASELINE_Y = 560;
const LEFT = 160;
const WIDTH = 1600;
const SPIKE = [[0, 0], [12, -34], [22, 0], [30, 58], [38, -190], [47, 96], [55, 0]];

export const PulseScene = ({scene}: {scene: PulseSpec}) => {
	const elapsed = useSecondsSinceCue(scene.start);
	const penX = LEFT + Math.min(1, Math.max(0, elapsed / scene.spanSeconds)) * WIDTH;
	const spikes = scene.beats.flatMap((beat) => SPIKE.map(([x, y]) => `${LEFT + (beat / scene.spanSeconds) * WIDTH + x},${BASELINE_Y + y}`));
	const trace = [`${LEFT},${BASELINE_Y}`, ...spikes, `${LEFT + WIDTH},${BASELINE_Y}`].join(' ');
	return (
		<AbsoluteFill style={{background: 'rgba(1,5,10,0.72)'}}>
			<svg width={1920} height={1080}>
				<clipPath id="drawn">
					<rect x={0} y={0} width={penX} height={1080} />
				</clipPath>
				{elapsed >= 0 ? <polyline points={trace} clipPath="url(#drawn)" fill="none" stroke={EVIDENCE_COLOUR.reference} strokeWidth={6} strokeLinejoin="round" /> : null}
			</svg>
		</AbsoluteFill>
	);
};
