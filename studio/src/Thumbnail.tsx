import {AbsoluteFill, Img, staticFile} from 'remotion';
import type {Point} from './episode';
import {fontFamily} from './theme';

const HINT_COLOUR = 'rgb(255,214,92)';

export type ThumbnailProps = {
	plate: string;
	words: {text: string; accent: boolean}[];
	place: {left?: number; right?: number; top?: number; bottom?: number};
	size: number;
	outline: {points: Point[]; scale: number; shift: Point} | null;
	graded: boolean;
	// dark outline width in px around every word, for words over bright fire
	stroke?: number;
};

const centreOf = (points: Point[]): Point => {
	const middle = (axis: 0 | 1) => (Math.min(...points.map((point) => point[axis])) + Math.max(...points.map((point) => point[axis]))) / 2;
	return [middle(0), middle(1)];
};

const LargerSelf = ({points, scale, shift}: NonNullable<ThumbnailProps['outline']>) => {
	const [centreX, centreY] = centreOf(points);
	const enlarged = points.map(([x, y]) => `${centreX + (x - centreX) * scale + shift[0]},${centreY + (y - centreY) * scale + shift[1]}`);
	return (
		<svg width={1920} height={1080} style={{position: 'absolute'}}>
			<polygon points={enlarged.join(' ')} fill="rgba(255,214,92,0.07)" stroke={HINT_COLOUR} strokeWidth={13} strokeDasharray="46 28" strokeLinecap="round" strokeLinejoin="round" />
		</svg>
	);
};

export const Thumbnail = ({plate, words, place, size, outline, graded, stroke}: ThumbnailProps) => (
	<AbsoluteFill style={{background: 'rgb(1,8,18)'}}>
		<Img src={staticFile(plate)} style={{filter: graded ? 'contrast(1.18) brightness(1.18) saturate(1.2)' : undefined}} />
		{outline ? <LargerSelf {...outline} /> : null}
		<div style={{position: 'absolute', ...place, font: `700 ${size}px/0.9 ${fontFamily}`, whiteSpace: 'nowrap', WebkitTextStroke: stroke ? `${stroke}px rgb(4,8,14)` : undefined, paintOrder: 'stroke fill', textShadow: '0 6px 26px rgba(0,6,14,0.95), 0 0 70px rgba(0,6,14,0.8)'}}>
			{words.map(({text, accent}) => (
				<div key={text} style={{color: accent ? HINT_COLOUR : 'white'}}>{text}</div>
			))}
		</div>
	</AbsoluteFill>
);
