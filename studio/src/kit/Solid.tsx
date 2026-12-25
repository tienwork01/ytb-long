import {useId} from 'react';
import {EVIDENCE_COLOUR} from '../theme';
import type {Shape} from './shapes';

export const Solid = ({shape, width, drawn}: {shape: Shape; width: number; drawn: number}) => {
	const clipId = useId();
	return (
		<g>
			<clipPath id={clipId}>
				<rect x={-2} y={-2} width={width * drawn + 4} height={width} />
			</clipPath>
			<g clipPath={`url(#${clipId})`} fill={EVIDENCE_COLOUR.reference}>
				{shape.polygons.map((polygon, index) => (
					<polygon key={index} points={polygon.map(([x, y]) => `${x * width},${y * width}`).join(' ')} />
				))}
			</g>
		</g>
	);
};
