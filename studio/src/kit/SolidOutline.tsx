import {EVIDENCE_COLOUR} from '../theme';
import type {Shape} from './shapes';

const STROKE = 6;

export const SolidOutline = ({shape, width, drawn}: {shape: Shape; width: number; drawn: number}) => {
	const scale = width - STROKE;
	return (
		<g transform={`translate(${STROKE / 2} ${STROKE / 2})`} fill="none" stroke={EVIDENCE_COLOUR.measured} strokeWidth={STROKE} strokeLinejoin="round">
			{shape.polygons.map((polygon, index) => (
				<polygon key={index} points={polygon.map(([x, y]) => `${x * scale},${y * scale}`).join(' ')} pathLength={1} strokeDasharray={drawn < 1 ? `${drawn} 1` : undefined} />
			))}
		</g>
	);
};
