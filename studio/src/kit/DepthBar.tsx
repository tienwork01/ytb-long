import {interpolate} from 'remotion';
import {useSceneProps, useSecondsSinceCue} from '../cues';
import type {DepthMark} from '../episode';
import {TEXT_COLOUR} from '../theme';
import {snoutHeight} from './shapes';
import type {Shape} from './shapes';

const CAP_HALF_WIDTH = 24;
const GROW_SECONDS = 0.6;

export const DepthBar = ({mark, shape, width}: {mark: DepthMark; shape: Shape; width: number}) => {
	const {facts} = useSceneProps();
	const progress = interpolate(useSecondsSinceCue(mark.cue), [0, GROW_SECONDS], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
	const half = (width / facts[mark.finenessFact].value / 2) * progress;
	const x = mark.atFraction * width;
	const y = snoutHeight(shape) * width;
	return progress > 0 ? (
		<path d={`M ${x} ${y - half} V ${y + half} M ${x - CAP_HALF_WIDTH} ${y - half} H ${x + CAP_HALF_WIDTH} M ${x - CAP_HALF_WIDTH} ${y + half} H ${x + CAP_HALF_WIDTH}`} stroke={TEXT_COLOUR} strokeWidth={7} />
	) : null;
};
