import {loadFont} from '@remotion/google-fonts/BarlowCondensed';
import type {Evidence} from './episode';

export const {fontFamily} = loadFont('normal', {weights: ['600', '700'], subsets: ['latin']});

export const EVIDENCE_COLOUR: Record<Evidence, string> = {
	fossil: 'rgb(224,176,104)',
	inference: 'rgb(110,210,240)',
	faint: 'rgba(110,210,240,0.5)',
	reference: 'rgb(235,238,240)',
	measured: 'rgb(235,238,240)',
};

export const TEXT_COLOUR = 'rgb(246,248,249)';
export const MUTED_COLOUR = 'rgb(188,190,190)';
export const DRAW_SECONDS = 1;
