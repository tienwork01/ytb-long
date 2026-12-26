import {Video} from '@remotion/media';
import type {CSSProperties} from 'react';
import {AbsoluteFill, Easing, Img, interpolate, Sequence, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {cueSeconds, useSceneProps} from '../cues';
import type {Point, Shot, ShotShade} from '../episode';
import {CREDIT_PLACE, DISCLOSURE_PLACE, FinePrint} from './Labels';

const DISSOLVE_FRAMES = 5;
const CENTRED: Point = [50, 50];
const NO_ZOOM: Point = [1, 1];

const SHADE: Record<ShotShade, string> = {
	none: 'none',
	left: 'linear-gradient(90deg, rgba(5,6,8,0.86) 0%, rgba(5,6,8,0.66) 34%, rgba(5,6,8,0) 66%), linear-gradient(0deg, rgba(5,6,8,0.7) 0%, rgba(5,6,8,0) 24%)',
	bottom: 'linear-gradient(0deg, rgba(5,6,8,0.88) 0%, rgba(5,6,8,0.5) 24%, rgba(5,6,8,0) 46%)',
	all: 'linear-gradient(rgba(1,10,18,0.74), rgba(1,10,18,0.74))',
};

const NOTE_SHADE = 'radial-gradient(ellipse 1500px 330px at 100% 0%, rgba(5,6,8,0.62) 0%, rgba(5,6,8,0.5) 35%, rgba(5,6,8,0.2) 70%, rgba(5,6,8,0) 100%)';

const FOOTAGE_NOTE_SHADE = 'radial-gradient(ellipse 1050px 420px at 100% 0%, rgba(5,6,8,0.8) 0%, rgba(5,6,8,0.66) 32%, rgba(5,6,8,0.26) 68%, rgba(5,6,8,0) 100%)';

const isOwnPicture = (file: string) => file.includes('/shot-');

const isStill = (file: string) => /\.(png|jpe?g)$/.test(file);

const ShotPicture = ({shot, frames, dissolves}: {shot: Shot; frames: number; dissolves: boolean}) => {
	const frame = useCurrentFrame();
	const {fps} = useVideoConfig();
	const travel = interpolate(frame, [0, frames], [0, 1], {extrapolateRight: 'clamp', easing: Easing.inOut(Easing.sin)});
	const between = ([from, to]: Point) => from + (to - from) * travel;
	const [focus, focusTo] = [shot.focus ?? CENTRED, shot.focusTo ?? shot.focus ?? CENTRED];
	const [x, y] = [between([focus[0], focusTo[0]]), between([focus[1], focusTo[1]])];
	const style: CSSProperties = {width: 1920, height: 1080, objectFit: 'cover', objectPosition: `${x}% ${y}%`, scale: String(between(shot.zoom ?? NO_ZOOM)), transformOrigin: `${x}% ${y}%`, filter: shot.grade};
	const opacity = dissolves ? interpolate(frame, [0, DISSOLVE_FRAMES], [0, 1], {extrapolateRight: 'clamp'}) : 1;
	return (
		<AbsoluteFill style={{opacity, overflow: 'hidden', backgroundColor: 'rgb(2,9,17)'}}>
			{isStill(shot.file) ? <Img src={staticFile(shot.file)} style={style} /> : <Video src={staticFile(shot.file)} trimBefore={Math.round((shot.startAt ?? 0) * fps)} muted style={style} />}
			<AbsoluteFill style={{background: SHADE[shot.shade ?? 'bottom']}} />
			{shot.note ? <AbsoluteFill style={{background: isOwnPicture(shot.file) ? NOTE_SHADE : FOOTAGE_NOTE_SHADE}} /> : null}
			{shot.credit ? <FinePrint text={shot.credit} place={CREDIT_PLACE} /> : null}
			{shot.note ? <FinePrint text={shot.note} place={DISCLOSURE_PLACE} /> : null}
		</AbsoluteFill>
	);
};

export const Shots = ({shots}: {shots: Shot[]}) => {
	const props = useSceneProps();
	const {fps, durationInFrames} = useVideoConfig();
	const starts = shots.map((shot) => (shot.cue ? Math.round(cueSeconds(props, shot.cue) * fps) : 0));
	return (
		<>
			{shots.map((shot, index) => {
				const end = index === shots.length - 1 ? durationInFrames : starts[index + 1] + DISSOLVE_FRAMES;
				return (
					<Sequence key={`${shot.file}-${index}`} from={starts[index]} durationInFrames={end - starts[index]}>
						<ShotPicture shot={shot} frames={end - starts[index]} dissolves={index > 0 && shot.note === shots[index - 1].note} />
					</Sequence>
				);
			})}
		</>
	);
};
