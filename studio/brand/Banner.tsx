import {AbsoluteFill, Img, random, staticFile} from 'remotion';
import {Mark} from './Mark';
import {ABYSS, BONE, BRASS, fontFamily} from './palette';

export const BANNER = {width: 2560, height: 1440};
export const SAFE = {left: 508, top: 508, width: 1544, height: 424};

const WHALE_FT = 90;
const DIVER_FT = 6;
const PX_PER_FT = 7.2;
const WHALE = {left: SAFE.left + 834, middle: SAFE.top + 128};
const RULER_Y = SAFE.top + 314;
const SPRITE_HEIGHT_SHARE = 1040 / 2400;
const DIVER_DRAWN_HEIGHT = 60;
const LABEL = {fontFamily, fontWeight: 600, fontSize: 52, fill: BONE};
const DIVER = 'M7 6 a6 6 0 1 0 12 0 a6 6 0 1 0 -12 0 M6 14 L20 14 L26 32 L22 34 L18 24 L18 36 L22 60 L16 60 L13 40 L10 60 L4 60 L8 36 L8 24 L4 34 L0 32 Z';
const SHAFTS = [260, 760, 1340, 1880, 2380];
const SPECKS = 170;

const Water = () => (
	<AbsoluteFill style={{background: `linear-gradient(180deg, rgb(10,112,138) 0%, rgb(5,72,96) 30%, rgb(3,42,60) 60%, ${ABYSS} 100%)`}}>
		<svg width={BANNER.width} height={BANNER.height}>
			<defs>
				<linearGradient id="shaft" x1="0" y1="0" x2="0" y2="1">
					<stop offset="0" stopColor="rgb(130,214,226)" stopOpacity={0.34} />
					<stop offset="0.85" stopColor="rgb(58,150,176)" stopOpacity={0} />
				</linearGradient>
			</defs>
			<g style={{filter: 'blur(38px)'}}>
				{SHAFTS.map((x) => (
					<polygon key={x} points={`${x},-40 ${x + 190},-40 ${x - 90},1320 ${x - 500},1320`} fill="url(#shaft)" />
				))}
			</g>
			{Array.from({length: SPECKS}, (_, index) => (
				<circle key={index} cx={random(`x${index}`) * BANNER.width} cy={random(`y${index}`) * BANNER.height} r={1 + 2.4 * random(`r${index}`)} fill="rgb(150,190,200)" opacity={0.35 * random(`o${index}`)} />
			))}
		</svg>
	</AbsoluteFill>
);

const Whale = () => {
	const width = WHALE_FT * PX_PER_FT;
	const height = width * SPRITE_HEIGHT_SHARE;
	return <Img src={staticFile('assets/body-whale-side.png')} style={{position: 'absolute', left: WHALE.left, top: WHALE.middle - height / 2, width, height, filter: 'brightness(1.35) contrast(1.05)'}} />;
};

const Diver = () => {
	const height = DIVER_FT * PX_PER_FT;
	const top = RULER_Y - height - 34;
	return (
		<g transform={`translate(${WHALE.left + 8} ${top})`}>
			<path d={DIVER} fill={BONE} transform={`scale(${height / DIVER_DRAWN_HEIGHT})`} />
			<text {...LABEL} x={32} y={40}>6 ft</text>
		</g>
	);
};

const Ruler = () => (
	<g stroke={BRASS} strokeWidth={4}>
		<g stroke="none">
			<text {...LABEL} x={WHALE.left} y={RULER_Y + 54}>0</text>
			<text {...LABEL} x={WHALE.left + WHALE_FT * PX_PER_FT} y={RULER_Y + 54} textAnchor="end">{WHALE_FT} ft</text>
		</g>
		<line x1={WHALE.left} x2={WHALE.left + WHALE_FT * PX_PER_FT} y1={RULER_Y} y2={RULER_Y} />
		{Array.from({length: WHALE_FT / 5 + 1}, (_, index) => {
			const x = WHALE.left + index * 5 * PX_PER_FT;
			return <line key={index} x1={x} x2={x} y1={RULER_Y} y2={RULER_Y - (index % 2 ? 13 : 24)} />;
		})}
	</g>
);

const Wordmark = () => (
	<div style={{position: 'absolute', left: SAFE.left + 26, top: SAFE.top, height: SAFE.height, display: 'flex', alignItems: 'center', gap: 10, fontFamily, whiteSpace: 'nowrap'}}>
		<Mark size={270} />
		<div>
			<div style={{fontWeight: 700, fontSize: 136, lineHeight: 0.92, letterSpacing: 2, color: BONE}}>TRUE</div>
			<div style={{fontWeight: 700, fontSize: 136, lineHeight: 0.92, letterSpacing: 2, color: BONE}}>FATHOMS</div>
			<div style={{fontWeight: 600, fontSize: 56, lineHeight: 1, marginTop: 20, letterSpacing: 1, color: BRASS}}>How do we know?</div>
		</div>
	</div>
);

export const Banner = () => (
	<AbsoluteFill>
		<Water />
		<Whale />
		<svg width={BANNER.width} height={BANNER.height} style={{position: 'absolute'}}>
			<Diver />
			<Ruler />
		</svg>
		<Wordmark />
	</AbsoluteFill>
);
