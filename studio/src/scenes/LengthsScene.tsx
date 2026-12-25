import {AbsoluteFill, Easing, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {cueSeconds, useSceneProps, useSecondsSinceCue} from '../cues';
import type {LengthItem, LengthMark, LengthsSpec} from '../episode';
import {BoneRow} from '../kit/BoneRow';
import {Column} from '../kit/Column';
import {DepthBar} from '../kit/DepthBar';
import {Ruler} from '../kit/Ruler';
import {GhostBody} from '../kit/GhostBody';
import {Outlined} from '../kit/Outlined';
import {findShape} from '../kit/shapes';
import {DRAW_SECONDS, TEXT_COLOUR} from '../theme';

const GROWTH_SECONDS = 0.5;

const clampedProgress = (elapsed: number, seconds = DRAW_SECONDS) => interpolate(elapsed, [0, seconds], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});

const ItemShape = ({item, width, finalWidth, drawn}: {item: LengthItem; width: number; finalWidth: number; drawn: number}) => {
	const laneHeight = item.lane[1] - item.lane[0];
	if (item.shape === 'column') {
		return <Column width={width} height={laneHeight} drawn={drawn} />;
	}
	if (item.shape === 'bone-row') {
		return <BoneRow count={item.count ?? 1} width={width} height={laneHeight} drawn={drawn} />;
	}
	const shape = findShape(item.shape);
	const height = shape.heightRatio * width;
	if (height > laneHeight) {
		throw new Error(`Item ${item.id} is ${Math.ceil(height)} px high but its lane is ${laneHeight} px`);
	}
	return (
		<g transform={`translate(0 ${(laneHeight - height) / 2})`}>
			{item.body ? <GhostBody shapeName={item.shape} shape={shape} style={item.body} evidence={item.evidence} width={width} drawn={drawn} /> : null}
			<Outlined shape={shape} evidence={item.evidence} width={width} finalWidth={finalWidth} drawn={drawn} />
			{item.depth ? <DepthBar mark={item.depth} shape={shape} width={width} /> : null}
		</g>
	);
};

const useStretch = (item: LengthItem, pxPerFt: number) => {
	const {facts, ...props} = useSceneProps();
	const seconds = useCurrentFrame() / useVideoConfig().fps;
	const steps = [...(item.fromFact && item.cue ? [{fact: item.fact, cue: item.cue}] : []), ...(item.growth ?? [])];
	const start = facts[item.fromFact ?? item.fact].value;
	const widthFt = steps.reduce((width, step) => width + (facts[step.fact].value - width) * Easing.inOut(Easing.cubic)(clampedProgress(seconds - cueSeconds({facts, ...props}, step.cue), item.growth ? GROWTH_SECONDS : DRAW_SECONDS)), start);
	const lastFt = facts[steps.at(-1)?.fact ?? item.fact].value;
	return {width: widthFt * pxPerFt, finalWidth: lastFt * pxPerFt};
};

const ScaledItem = ({item, scene}: {item: LengthItem; scene: LengthsSpec}) => {
	const {width, finalWidth} = useStretch(item, scene.pxPerFt);
	const elapsed = useSecondsSinceCue(item.cue);
	if (elapsed < 0 && !item.fromFact) {
		return null;
	}
	const firstPixels = 0.02;
	const drawn = item.fromFact ? 1 : Math.max(firstPixels, clampedProgress(elapsed, item.drawSeconds && item.drawSeconds - 0.2));
	return (
		<g transform={`translate(${scene.originX + (item.offsetFt ?? 0) * scene.pxPerFt} ${item.lane[0]})`}>
			<ItemShape item={item} width={width} finalWidth={finalWidth} drawn={drawn} />
		</g>
	);
};

const Difference = ({mark, scene}: {mark: LengthMark; scene: LengthsSpec}) => {
	const {facts} = useSceneProps();
	const progress = clampedProgress(useSecondsSinceCue(mark.cue));
	const [from, to] = [mark.fromFact, mark.toFact].map((name) => scene.originX + facts[name].value * scene.pxPerFt);
	return (
		<g stroke={TEXT_COLOUR} strokeWidth={5} opacity={progress > 0 ? 1 : 0}>
			<line x1={from} x2={from} y1={mark.y - 22} y2={mark.y + 22} />
			<line x1={from} x2={from + (to - from) * progress} y1={mark.y} y2={mark.y} />
			<line x1={from + (to - from) * progress} x2={from + (to - from) * progress} y1={mark.y - 22} y2={mark.y + 22} />
		</g>
	);
};

export const LengthsScene = ({scene}: {scene: LengthsSpec}) => {
	const {facts} = useSceneProps();
	const itemEnds = scene.items.map((item) => facts[item.growth?.at(-1)?.fact ?? item.fact].value + (item.offsetFt ?? 0));
	const markEnds = (scene.marks ?? []).map((mark) => facts[mark.toFact].value);
	const longest = Math.max(...itemEnds, ...markEnds);
	return (
		<AbsoluteFill>
			<svg width={1920} height={1080}>
				{scene.hideRuler ? null : <Ruler pxPerFt={scene.pxPerFt} originX={scene.originX} y={scene.rulerY} lengthFt={longest} />}
				{scene.items.map((item) => (
					<ScaledItem key={item.id} item={item} scene={scene} />
				))}
				{(scene.marks ?? []).map((mark) => (
					<Difference key={mark.cue} mark={mark} scene={scene} />
				))}
			</svg>
		</AbsoluteFill>
	);
};
