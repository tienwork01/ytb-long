import {EVIDENCE_COLOUR} from '../theme';
import {dashOutline} from './dashes';
import {findShape} from './shapes';

const GHOST_STROKE = 3;
const DASH_PERIOD_PX = 13;

type BoneRowProps = {count: number; width: number; height: number; drawn: number};

export const BoneRow = ({count, width, height, drawn}: BoneRowProps) => {
	const [polygon] = findShape('axis-bone').polygons;
	const slot = width / count;
	const top = (height - findShape('axis-bone').heightRatio * slot) / 2;
	const inner = slot - GHOST_STROKE;
	const dashes = dashOutline(polygon, DASH_PERIOD_PX / slot);
	return (
		<g transform={`translate(0 ${top})`}>
			<polygon points={polygon.map(([x, y]) => `${x * slot},${y * slot}`).join(' ')} fill={EVIDENCE_COLOUR.fossil} />
			{Array.from({length: Math.ceil(count * drawn) - 1}, (_, index) => (
				<g key={index} transform={`translate(${(index + 1) * slot + GHOST_STROKE / 2} ${GHOST_STROKE / 2})`} fill="none" stroke={EVIDENCE_COLOUR.inference} strokeWidth={GHOST_STROKE}>
					{dashes.map((dash, place) => (
						<polyline key={place} points={dash.map(([x, y]) => `${x * inner},${y * inner}`).join(' ')} />
					))}
				</g>
			))}
		</g>
	);
};
