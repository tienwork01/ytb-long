import {AbsoluteFill, random, useCurrentFrame, useVideoConfig} from 'remotion';

const PARTICLE_COUNT = 110;

const Particle = ({index}: {index: number}) => {
	const seconds = useCurrentFrame() / useVideoConfig().fps;
	const depth = 0.3 + 0.7 * random(`depth-${index}`);
	const x = (random(`x-${index}`) * 2020 + seconds * 52 * depth) % 2020;
	const y = (random(`y-${index}`) * 1140 + seconds * 20 * depth) % 1140;
	return <circle cx={x - 50} cy={y - 30} r={1 + 2.2 * depth} fill="rgb(92,120,134)" opacity={0.55 * depth} />;
};

const LightShaft = ({index}: {index: number}) => {
	const seconds = useCurrentFrame() / useVideoConfig().fps;
	const sway = Math.sin(seconds * 0.8 + index * 1.7) * 170;
	const left = 190 + index * 430 + sway;
	return <polygon points={`${left},-20 ${left + 150},-20 ${left - 60},1100 ${left - 420},1100`} fill="url(#shaft)" />;
};

export const Backdrop = () => (
	<AbsoluteFill style={{background: 'linear-gradient(180deg, rgb(3,56,78) 0%, rgb(3,40,58) 30%, rgb(2,20,34) 68%, rgb(1,8,18) 100%)'}}>
		<svg width={1920} height={1080}>
			<defs>
				<linearGradient id="shaft" x1="0" y1="0" x2="0" y2="1">
					<stop offset="0" stopColor="rgb(58,150,176)" stopOpacity={0.36} />
					<stop offset="0.8" stopColor="rgb(58,150,176)" stopOpacity={0} />
				</linearGradient>
			</defs>
			<g style={{filter: 'blur(34px)'}}>
				{[0, 1, 2, 3].map((index) => (
					<LightShaft key={index} index={index} />
				))}
			</g>
			{Array.from({length: PARTICLE_COUNT}, (_, index) => (
				<Particle key={index} index={index} />
			))}
		</svg>
	</AbsoluteFill>
);
