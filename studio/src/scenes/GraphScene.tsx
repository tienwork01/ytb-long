import {AbsoluteFill, Easing, interpolate, random} from 'remotion';
import {useSceneProps, useSecondsSinceCue} from '../cues';
import type {GraphBand, GraphReadout, GraphSpec, Point} from '../episode';
import {EVIDENCE_COLOUR, fontFamily, MUTED_COLOUR} from '../theme';

const PLOT = {left: 780, right: 1780, top: 170, bottom: 900};
const DOT_SPREAD_SECONDS = 1.6;
const DRAW_SECONDS = 1;

type Placement = (x: number, y: number) => Point;

const progressOf = (elapsed: number, seconds = DRAW_SECONDS) => interpolate(elapsed, [0, seconds], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.cubic)});

const placementFor = ({xMax, yMax}: GraphSpec): Placement => (x, y) => [PLOT.left + (x / xMax) * (PLOT.right - PLOT.left), PLOT.bottom - (y / yMax) * (PLOT.bottom - PLOT.top)];

const Axes = ({scene, place}: {scene: GraphSpec; place: Placement}) => {
	const feet = Array.from({length: Math.floor(scene.yMax / 10)}, (_, index) => (index + 1) * 10);
	return (
		<g stroke={MUTED_COLOUR} strokeWidth={3} style={{font: `600 40px ${fontFamily}`}}>
			<path d={`M ${PLOT.left} ${PLOT.top} V ${PLOT.bottom} H ${PLOT.right}`} fill="none" />
			{feet.map((value) => (
				<g key={value}>
					<line x1={PLOT.left} x2={PLOT.right} y1={place(0, value)[1]} y2={place(0, value)[1]} strokeOpacity={0.16} />
					<text x={PLOT.left - 16} y={place(0, value)[1] + 14} textAnchor="end" stroke="none" fill={MUTED_COLOUR}>{value} ft</text>
				</g>
			))}
			<text x={(PLOT.left + PLOT.right) / 2} y={PLOT.bottom + 58} textAnchor="middle" stroke="none" fill={MUTED_COLOUR}>width of the biggest vertebra</text>
			<text x={PLOT.left} y={PLOT.top - 28} textAnchor="middle" stroke="none" fill={MUTED_COLOUR}>length of the shark</text>
		</g>
	);
};

const Dot = ({place, dot, index, count, cue}: {place: Placement; dot: Point; index: number; count: number; cue?: string}) => {
	const appear = progressOf(useSecondsSinceCue(cue) - (index / count) * DOT_SPREAD_SECONDS, 0.35);
	const [x, y] = place(...dot);
	return <circle cx={x} cy={y - (1 - appear) * (90 + 40 * random(index))} r={11} fill={EVIDENCE_COLOUR.reference} opacity={appear} />;
};

const FitLine = ({scene, place}: {scene: GraphSpec; place: Placement}) => {
	const {facts} = useSceneProps();
	const drawn = progressOf(useSecondsSinceCue(scene.line.cue));
	const slope = facts[scene.line.yFact].value / facts[scene.line.xFact].value;
	const reach = Math.min(scene.xMax, scene.yMax / slope) * drawn;
	const solidEnd = Math.min(reach, scene.line.solidUntilX);
	const [start, bend, end] = [0, solidEnd, reach].map((x) => place(x, x * slope));
	return drawn > 0 ? (
		<g stroke={EVIDENCE_COLOUR.inference} strokeWidth={7}>
			<line x1={start[0]} y1={start[1]} x2={bend[0]} y2={bend[1]} />
			<line x1={bend[0]} y1={bend[1]} x2={end[0]} y2={end[1]} strokeDasharray="20 14" />
		</g>
	) : null;
};

const Readout = ({readout, place}: {readout: GraphReadout; place: Placement}) => {
	const {facts} = useSceneProps();
	const elapsed = useSecondsSinceCue(readout.cue);
	const [up, across] = [progressOf(elapsed), progressOf(elapsed - DRAW_SECONDS)];
	const [x, y] = place(facts[readout.xFact].value, facts[readout.yFact].value);
	return up > 0 ? (
		<g stroke={EVIDENCE_COLOUR.fossil} strokeWidth={6} fill={EVIDENCE_COLOUR.fossil}>
			<line x1={x} y1={PLOT.bottom} x2={x} y2={PLOT.bottom + (y - PLOT.bottom) * up} />
			<circle cx={x} cy={PLOT.bottom} r={13} stroke="none" />
			{across > 0 ? <line x1={x} y1={y} x2={x + (PLOT.left - x) * across} y2={y} /> : null}
			{across > 0 ? <circle cx={x} cy={y} r={13} stroke="none" /> : null}
		</g>
	) : null;
};

const Band = ({band, place, xMax}: {band: GraphBand; place: Placement; xMax: number}) => {
	const {facts} = useSceneProps();
	const shown = progressOf(useSecondsSinceCue(band.cue), 0.6);
	const [bottom, top] = [band.fromFact, band.toFact].map((name) => place(xMax, facts[name].value)[1]);
	return <rect x={PLOT.left} y={top} width={(PLOT.right - PLOT.left) * shown} height={bottom - top} fill={EVIDENCE_COLOUR.reference} opacity={0.2} />;
};

export const GraphScene = ({scene}: {scene: GraphSpec}) => {
	const place = placementFor(scene);
	return (
		<AbsoluteFill>
			<svg width={1920} height={1080}>
				<Axes scene={scene} place={place} />
				{scene.band ? <Band band={scene.band} place={place} xMax={scene.xMax} /> : null}
				<FitLine scene={scene} place={place} />
				{scene.dots.map((dot, index) => (
					<Dot key={index} place={place} dot={dot} index={index} count={scene.dots.length} cue={scene.dotsCue} />
				))}
				{scene.readout ? <Readout readout={scene.readout} place={place} /> : null}
			</svg>
		</AbsoluteFill>
	);
};
