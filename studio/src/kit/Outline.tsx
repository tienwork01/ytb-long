import {useMemo} from 'react';
import {EVIDENCE_COLOUR} from '../theme';
import {dashOutline} from './dashes';
import type {Shape} from './shapes';

const STROKE = 6;
const DASH_PERIOD_PX = 30;

type OutlineProps = {shape: Shape; evidence: 'inference' | 'faint'; width: number; finalWidth: number; drawn: number};

export const Outline = ({shape, evidence, width, finalWidth, drawn}: OutlineProps) => {
	const dashes = useMemo(() => shape.polygons.flatMap((polygon) => dashOutline(polygon, DASH_PERIOD_PX / finalWidth)), [shape, finalWidth]);
	const scale = width - STROKE;
	const visible = dashes.slice(0, Math.ceil(dashes.length * drawn));
	return (
		<g transform={`translate(${STROKE / 2} ${STROKE / 2})`} fill="none" stroke={EVIDENCE_COLOUR[evidence]} strokeWidth={STROKE}>
			{visible.map((dash, index) => (
				<polyline key={index} points={dash.map(([x, y]) => `${x * scale},${y * scale}`).join(' ')} />
			))}
		</g>
	);
};
