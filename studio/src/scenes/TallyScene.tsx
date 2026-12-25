import {AbsoluteFill} from 'remotion';
import {useSceneProps, useSecondsSinceCue} from '../cues';
import type {TallyGroup, TallySpec} from '../episode';
import {DRAW_SECONDS, EVIDENCE_COLOUR} from '../theme';

const RADIUS_SHARE = 0.4;
const MIN_RING_STROKE = 6;
const RING_STROKE_SHARE = 0.14;

const Group = ({group}: {group: TallyGroup}) => {
	const {facts} = useSceneProps();
	const elapsed = useSecondsSinceCue(group.cue);
	const total = facts[group.fact].value;
	const [left, top, width, height] = group.area;
	const pitch = Math.min(width / group.columns, height / Math.ceil(total / group.columns));
	const radius = Math.min(pitch * RADIUS_SHARE, (pitch - 4) / 2);
	const seconds = group.drawSeconds ? group.drawSeconds - 0.2 : DRAW_SECONDS;
	const shown = elapsed < 0 ? 0 : Math.max(1, Math.ceil(total * Math.min(1, elapsed / seconds)));
	const colour = EVIDENCE_COLOUR[group.evidence];
	const stroke = Math.max(MIN_RING_STROKE, radius * RING_STROKE_SHARE);
	const isRing = group.evidence === 'inference';
	return (
		<g fill={isRing ? 'none' : colour} stroke={isRing ? colour : 'none'} strokeWidth={stroke}>
			{Array.from({length: shown}, (_, index) => (
				<circle key={index} cx={left + ((index % group.columns) + 0.5) * pitch} cy={top + (Math.floor(index / group.columns) + 0.5) * pitch} r={isRing ? radius - stroke / 2 : radius} />
			))}
		</g>
	);
};

export const TallyScene = ({scene}: {scene: TallySpec}) => (
	<AbsoluteFill>
		<svg width={1920} height={1080}>
			{scene.groups.map((group) => (
				<Group key={group.id} group={group} />
			))}
		</svg>
	</AbsoluteFill>
);
