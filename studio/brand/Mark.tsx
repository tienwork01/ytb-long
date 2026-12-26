import {ABYSS, BONE, BRASS} from './palette';

export const MARK_SIZE = 800;

const FLUKE = 'M400 322 C374 236 272 172 104 198 C88 201 86 216 100 221 C204 250 306 296 344 386 C358 420 362 446 362 482 L438 482 C438 446 442 420 456 386 C494 296 596 250 700 221 C714 216 712 201 696 198 C528 172 426 236 400 322 Z';
const STEM = {x: 362, y: 506, width: 76, height: 186, rx: 6};
const GAPS = [552, 622];
const GAP_HEIGHT = 24;
const OUTLINE = 44;

export const Mark = ({size, outlined}: {size: number; outlined?: boolean}) => (
	<svg width={size} height={size} viewBox={`0 0 ${MARK_SIZE} ${MARK_SIZE}`}>
		{outlined ? (
			<g fill={ABYSS} stroke={ABYSS} strokeWidth={OUTLINE} strokeLinejoin="round">
				<path d={FLUKE} />
				<rect {...STEM} />
			</g>
		) : null}
		<path d={FLUKE} fill={BONE} />
		<mask id="gaps">
			<rect width={MARK_SIZE} height={MARK_SIZE} fill="white" />
			{GAPS.map((y) => (
				<rect key={y} x={STEM.x} y={y} width={STEM.width} height={GAP_HEIGHT} fill="black" />
			))}
		</mask>
		<rect {...STEM} fill={BRASS} mask="url(#gaps)" />
	</svg>
);
