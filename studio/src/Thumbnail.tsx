import {AbsoluteFill, Img, staticFile} from 'remotion';
import type {Point} from './episode';
import {fontFamily} from './theme';

const HINT_COLOUR = 'rgb(255,214,92)';

export type ThumbnailProps = {
	plate: string;
	words: {text: string; accent: boolean; size?: number; stroke?: number}[];
	place: {left?: number; right?: number; top?: number; bottom?: number};
	size: number;
	outline: {points: Point[]; scale: number; shift: Point; width?: number} | null;
	graded: boolean;
};

const centreOf = (points: Point[]): Point => {
	const middle = (axis: 0 | 1) => (Math.min(...points.map((point) => point[axis])) + Math.max(...points.map((point) => point[axis]))) / 2;
	return [middle(0), middle(1)];
};

const LargerSelf = ({points, scale, shift, width = 13}: NonNullable<ThumbnailProps['outline']>) => {
	const [centreX, centreY] = centreOf(points);
	const enlarged = points.map(([x, y]) => `${centreX + (x - centreX) * scale + shift[0]},${centreY + (y - centreY) * scale + shift[1]}`);
	return (
		<svg width={1920} height={1080} style={{position: 'absolute'}}>
			<polygon points={enlarged.join(' ')} fill="rgba(255,214,92,0.07)" stroke={HINT_COLOUR} strokeWidth={width} strokeDasharray={`${46 * width / 13} ${28 * width / 13}`} strokeLinecap="round" strokeLinejoin="round" />
		</svg>
	);
};

export const Thumbnail = ({plate, words, place, size, outline, graded}: ThumbnailProps) => (
	<AbsoluteFill style={{background: 'rgb(1,8,18)'}}>
		<Img src={staticFile(plate)} style={{filter: graded ? 'contrast(1.18) brightness(1.18) saturate(1.2)' : undefined}} />
		{outline ? <LargerSelf {...outline} /> : null}
		<div style={{position: 'absolute', ...place, font: `700 ${size}px/0.9 ${fontFamily}`, whiteSpace: 'nowrap', textShadow: '0 6px 26px rgba(0,6,14,0.95), 0 0 70px rgba(0,6,14,0.8)'}}>
			{words.map(({text, accent, size: ownSize, stroke}) => (
				<div key={text} style={{color: accent ? HINT_COLOUR : 'white', fontSize: ownSize, ...(stroke ? {WebkitTextStroke: `${stroke}px rgb(1,8,18)`, paintOrder: 'stroke fill'} : {})}}>{text}</div>
			))}
		</div>
	</AbsoluteFill>
);
