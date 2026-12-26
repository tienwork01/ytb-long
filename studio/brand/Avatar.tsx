import {AbsoluteFill} from 'remotion';
import {Mark, MARK_SIZE} from './Mark';
import {ABYSS, LAGOON} from './palette';

export const Avatar = () => (
	<AbsoluteFill style={{background: `radial-gradient(circle at 50% 24%, ${LAGOON} 0%, rgb(3,46,64) 45%, ${ABYSS} 100%)`}}>
		<Mark size={MARK_SIZE} />
	</AbsoluteFill>
);

export const Watermark = () => (
	<AbsoluteFill>
		<Mark size={MARK_SIZE} outlined />
	</AbsoluteFill>
);
