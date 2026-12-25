import type {Evidence} from '../episode';
import {Outline} from './Outline';
import type {Shape} from './shapes';
import {Solid} from './Solid';
import {SolidOutline} from './SolidOutline';

type OutlinedProps = {shape: Shape; evidence: Evidence; width: number; finalWidth: number; drawn: number};

export const Outlined = ({shape, evidence, width, finalWidth, drawn}: OutlinedProps) => {
	switch (evidence) {
		case 'inference':
		case 'faint':
			return <Outline shape={shape} evidence={evidence} width={width} finalWidth={finalWidth} drawn={drawn} />;
		case 'measured':
			return <SolidOutline shape={shape} width={width} drawn={drawn} />;
		default:
			return <Solid shape={shape} width={width} drawn={drawn} />;
	}
};
