import {AbsoluteFill, Easing, interpolate} from 'remotion';
import {useSceneProps, useSecondsSinceCue} from '../cues';
import type {Bar, BarsSpec} from '../episode';
import {EVIDENCE_COLOUR, MUTED_COLOUR} from '../theme';

const STROKE = 6;
const GUIDE_REACH = 30;
const TICK_GAP = 6;
const TICK_LENGTH = 16;
const BACKDROP_DIMMER = 'rgba(2,14,26,0.45)';

const progressOf = (elapsed: number, seconds: number) => interpolate(elapsed, [0, seconds], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.cubic)});

const useScale = ({plot: [left, right], max}: BarsSpec) => {
	const {facts} = useSceneProps();
	return (fact: string) => left + (facts[fact].value / max) * (right - left);
};

const DashedBox = ({bar, from, to}: {bar: Bar; from: number; to: number}) => (
	<rect
		x={from + STROKE / 2}
		y={bar.lane[0] + STROKE / 2}
		width={Math.max(STROKE, to - from - STROKE)}
		height={bar.lane[1] - bar.lane[0] - STROKE}
		fill="rgba(110,210,240,0.12)"
		stroke={EVIDENCE_COLOUR[bar.evidence]}
		strokeWidth={STROKE}
		strokeDasharray="20 12"
	/>
);

const BarShape = ({bar, scene}: {bar: Bar; scene: BarsSpec}) => {
	const xOf = useScale(scene);
	const elapsed = useSecondsSinceCue(bar.cue);
	const progress = progressOf(elapsed, 1);
	const zero = scene.plot[0];
	if (elapsed < 0 && !bar.fromFact) {
		return null;
	}
	const start = bar.toFact ? xOf(bar.fact) : zero;
	const rest = bar.fromFact ? xOf(bar.fromFact) : start;
	const end = rest + (xOf(bar.toFact ?? bar.fact) - rest) * progress;
	const isSolid = !bar.toFact && (bar.evidence === 'reference' || bar.evidence === 'fossil');
	const middle = (bar.lane[0] + bar.lane[1]) / 2;
	return (
		<g>
			{bar.toFact ? <line x1={zero} x2={start} y1={middle} y2={middle} stroke={MUTED_COLOUR} strokeWidth={2} /> : null}
			{isSolid ? <rect x={zero} y={bar.lane[0]} width={Math.max(3, end - zero)} height={bar.lane[1] - bar.lane[0]} fill={EVIDENCE_COLOUR[bar.evidence]} /> : <DashedBox bar={bar} from={start} to={end} />}
		</g>
	);
};

const Benchmark = ({scene, fact, cue}: {scene: BarsSpec; fact: string; cue: string}) => {
	const xOf = useScale(scene);
	const drawn = progressOf(useSecondsSinceCue(cue), 0.6);
	const top = Math.min(...scene.bars.map(({lane}) => lane[0])) - GUIDE_REACH;
	const bottom = Math.max(...scene.bars.map(({lane}) => lane[1])) + GUIDE_REACH;
	const x = xOf(fact) + 0.5;
	return drawn > 0 ? <line x1={x} x2={x} y1={top} y2={top + (bottom - top) * drawn} stroke={EVIDENCE_COLOUR.reference} strokeWidth={5} /> : null;
};

const Ticks = ({scene, marks}: {scene: BarsSpec; marks: string[]}) => {
	const xOf = useScale(scene);
	const top = Math.max(...scene.bars.map(({lane}) => lane[1])) + GUIDE_REACH + TICK_GAP;
	return (
		<g stroke={MUTED_COLOUR} strokeWidth={3}>
			<line x1={scene.plot[0]} x2={scene.plot[1]} y1={top} y2={top} />
			{marks.map((fact) => (
				<line key={fact} x1={xOf(fact)} x2={xOf(fact)} y1={top} y2={top + TICK_LENGTH} />
			))}
		</g>
	);
};

export const BarsScene = ({scene}: {scene: BarsSpec}) => {
	const zero = scene.plot[0];
	const tops = scene.bars.map(({lane}) => lane[0]);
	const bottoms = scene.bars.map(({lane}) => lane[1]);
	return (
		<AbsoluteFill style={{backgroundColor: scene.shots ? undefined : BACKDROP_DIMMER}}>
			<svg width={1920} height={1080}>
				<line x1={zero - 2} x2={zero - 2} y1={Math.min(...tops) - GUIDE_REACH} y2={Math.max(...bottoms) + GUIDE_REACH} stroke={MUTED_COLOUR} strokeWidth={3} />
				{scene.bars.map((bar) => (
					<BarShape key={bar.id} bar={bar} scene={scene} />
				))}
				{scene.ticks ? <Ticks scene={scene} marks={scene.ticks} /> : null}
				{scene.benchmark ? <Benchmark scene={scene} {...scene.benchmark} /> : null}
			</svg>
		</AbsoluteFill>
	);
};
