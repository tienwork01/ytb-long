import {AbsoluteFill, CanvasImage, interpolate, staticFile} from 'remotion';
import {useSceneProps, useSecondsSinceCue} from '../cues';
import type {Point, RadiusSpec} from '../episode';
import {EVIDENCE_COLOUR} from '../theme';

const LINE_ANGLE = -Math.PI * 0.25;
const DASH_COUNT = 72;
const SWEEP_SECONDS = 1.6;
const LINE_SECONDS = 0.8;
const PHOTO_STILL_BEFORE_CUE = 0.3;
const PUSH_IN_PER_SECOND = 0.022;

const clampedProgress = (elapsed: number, duration: number) => interpolate(elapsed, [0, duration], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});

const onCircle = ([x, y]: Point, radius: number, angle: number): Point => [x + radius * Math.cos(angle), y + radius * Math.sin(angle)];

const Dash = ({centre, radius, index}: {centre: Point; radius: number; index: number}) => {
	const start = LINE_ANGLE + (index / DASH_COUNT) * 2 * Math.PI;
	const [x1, y1] = onCircle(centre, radius, start);
	const [x2, y2] = onCircle(centre, radius, start + (0.6 / DASH_COUNT) * 2 * Math.PI);
	return <path d={`M ${x1} ${y1} A ${radius} ${radius} 0 0 1 ${x2} ${y2}`} />;
};

const MeasuredRadius = ({centre, radius}: {centre: Point; radius: number}) => {
	const progress = clampedProgress(useSecondsSinceCue('radius'), LINE_SECONDS);
	const [x, y] = onCircle(centre, radius * progress, LINE_ANGLE);
	return progress > 0 ? (
		<g stroke={EVIDENCE_COLOUR.fossil} strokeWidth={9} fill={EVIDENCE_COLOUR.fossil}>
			<line x1={centre[0]} y1={centre[1]} x2={x} y2={y} />
			<circle cx={centre[0]} cy={centre[1]} r={9} />
		</g>
	) : null;
};

const SweptCircle = ({centre, radius}: {centre: Point; radius: number}) => {
	const progress = clampedProgress(useSecondsSinceCue('circle'), SWEEP_SECONDS);
	return (
		<g stroke={EVIDENCE_COLOUR.inference} strokeWidth={8} fill="none">
			{Array.from({length: Math.ceil(DASH_COUNT * progress)}, (_, index) => (
				<Dash key={index} centre={centre} radius={radius} index={index} />
			))}
		</g>
	);
};

export const RadiusScene = ({scene}: {scene: RadiusSpec}) => {
	const {facts} = useSceneProps();
	const radius = facts[scene.radiusFact].value * scene.pxPerMm;
	const enlargement = scene.pxPerMm / scene.photoPxPerMm;
	const secondsToStill = Math.min(0, useSecondsSinceCue('radius') + PHOTO_STILL_BEFORE_CUE);
	const approach = 1 + secondsToStill * PUSH_IN_PER_SECOND;
	return (
		<AbsoluteFill>
			<AbsoluteFill style={{background: `radial-gradient(760px 640px at ${scene.centre[0]}px ${scene.centre[1] + 40}px, rgba(96,150,166,0.42), rgba(96,150,166,0))`}} />
			<CanvasImage
				src={staticFile(scene.photo)}
				width={scene.photoSize[0] * enlargement}
				height={scene.photoSize[1] * enlargement}
				style={{position: 'absolute', filter: 'drop-shadow(0 26px 30px rgba(0,0,0,0.75)) drop-shadow(0 4px 6px rgba(0,0,0,0.6))', left: scene.centre[0] - scene.photoCentre[0] * enlargement, top: scene.centre[1] - scene.photoCentre[1] * enlargement, scale: String(approach), transformOrigin: `${scene.photoCentre[0] * enlargement}px ${scene.photoCentre[1] * enlargement}px`}}
			/>
			<svg width={1920} height={1080} style={{position: 'absolute'}}>
				<SweptCircle centre={scene.centre} radius={radius} />
				<MeasuredRadius centre={scene.centre} radius={radius} />
			</svg>
		</AbsoluteFill>
	);
};
