import {EVIDENCE_COLOUR} from '../theme';

const FOSSIL_COUNT = 141;
const GAP_AFTER_FOSSIL = [9, 23, 38, 52, 71, 88, 97, 112, 126, 134];
const SLOT_COUNT = FOSSIL_COUNT + GAP_AFTER_FOSSIL.length;

const isGap = (slot: number) => GAP_AFTER_FOSSIL.some((fossil, gapsBefore) => fossil + gapsBefore === slot);

const heightShare = (position: number) => 0.52 + 0.48 * Math.sin(Math.PI * Math.min(1, position * 0.82 + 0.14)) ** 0.8;

const Vertebra = ({x, width, height}: {x: number; width: number; height: number}) => (
	<g>
		<path d={`M ${x} ${-height / 2} H ${x + width} Q ${x + width * 0.72} 0 ${x + width} ${height / 2} H ${x} Q ${x + width * 0.28} 0 ${x} ${-height / 2} Z`} fill="url(#fossil-light)" />
		<rect x={x + width * 0.3} y={-height * 0.34} width={width * 0.14} height={height * 0.5} fill="rgb(255,226,170)" opacity={0.3} />
	</g>
);

const Placeholder = ({x, width, height}: {x: number; width: number; height: number}) => (
	<rect x={x + 1.5} y={-height / 2 + 1.5} width={width - 3} height={height - 3} fill="none" stroke={EVIDENCE_COLOUR.inference} strokeWidth={2} strokeDasharray="7 6" />
);

export const Column = ({width, height, drawn}: {width: number; height: number; drawn: number}) => {
	const slotWidth = width / SLOT_COUNT;
	const gutter = slotWidth * 0.12;
	const lastSlot = SLOT_COUNT - 1;
	const visible = Math.ceil(SLOT_COUNT * drawn);
	return (
		<g transform={`translate(0 ${height / 2})`}>
			<linearGradient id="fossil-light" gradientUnits="userSpaceOnUse" x1="0" x2="0" y1={-height / 2} y2={height / 2}>
				<stop offset="0" stopColor="rgb(244,204,136)" />
				<stop offset="0.4" stopColor={EVIDENCE_COLOUR.fossil} />
				<stop offset="1" stopColor="rgb(192,142,74)" />
			</linearGradient>
			{Array.from({length: visible}, (_, slot) => {
				const Piece = isGap(slot) ? Placeholder : Vertebra;
				const pieceWidth = slot === lastSlot ? slotWidth : slotWidth - gutter;
				return <Piece key={slot} x={slot * slotWidth} width={pieceWidth} height={height * heightShare(slot / lastSlot)} />;
			})}
		</g>
	);
};
