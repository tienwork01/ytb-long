import {fontFamily, MUTED_COLOUR} from '../theme';

const MAJOR_STEP_FT = 10;
const MINOR_STEP_FT = 2;

export const Ruler = ({pxPerFt, originX, y, lengthFt}: {pxPerFt: number; originX: number; y: number; lengthFt: number}) => {
	const ticks = Array.from({length: Math.floor(lengthFt / MINOR_STEP_FT) + 1}, (_, index) => index * MINOR_STEP_FT);
	return (
		<g stroke={MUTED_COLOUR} strokeWidth={2}>
			<line x1={originX} x2={originX + lengthFt * pxPerFt} y1={y} y2={y} />
			{ticks.map((feet) => {
				const major = feet % MAJOR_STEP_FT === 0;
				const x = originX + feet * pxPerFt;
				return (
					<g key={feet}>
						<line x1={x} x2={x} y1={y} y2={y - (major ? 16 : 7)} />
						{major ? (
							<text x={x} y={y + 33} textAnchor="middle" stroke="none" fill={MUTED_COLOUR} style={{font: `600 32px ${fontFamily}`}}>
								{feet === 0 ? '0 ft' : feet}
							</text>
						) : null}
					</g>
				);
			})}
		</g>
	);
};
