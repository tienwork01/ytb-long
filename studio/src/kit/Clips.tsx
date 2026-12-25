import {Video} from '@remotion/media';
import {AbsoluteFill, interpolate, Sequence, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {cueSeconds, useSceneProps} from '../cues';
import type {Clip} from '../episode';
import {CREDIT_PLACE, FinePrint, headlineStyle} from './Labels';

const FADE_FRAMES = 9;
const TAIL_FRAMES = 2 * FADE_FRAMES;

const ClipPicture = ({clip, fadeOutFrame}: {clip: Clip; fadeOutFrame: number}) => {
	const frame = useCurrentFrame();
	const opacity = interpolate(frame, [0, FADE_FRAMES, fadeOutFrame, fadeOutFrame + FADE_FRAMES], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
	return (
		<AbsoluteFill style={{opacity}}>
			<Video src={staticFile(clip.file)} muted style={{width: 1920, height: 1080, filter: clip.grade}} />
			<AbsoluteFill style={{background: 'linear-gradient(0deg, rgba(0,6,12,0.82) 0%, rgba(0,6,12,0) 36%)'}} />
			<div style={{...headlineStyle, position: 'absolute', left: clip.at[0], top: clip.at[1]}}>{clip.caption}</div>
			<FinePrint text={clip.credit} place={CREDIT_PLACE} />
		</AbsoluteFill>
	);
};

export const Clips = ({clips}: {clips: Clip[]}) => {
	const props = useSceneProps();
	const {fps} = useVideoConfig();
	const frameOf = (cue: string) => Math.round(cueSeconds(props, cue) * fps);
	return (
		<>
			{clips.map((clip, index) => {
				const shownFrames = frameOf(clip.until) - frameOf(clip.cue);
				const isCoveredByNext = index < clips.length - 1;
				return (
					<Sequence key={clip.file} from={frameOf(clip.cue)} durationInFrames={shownFrames + TAIL_FRAMES}>
						<ClipPicture clip={clip} fadeOutFrame={shownFrames + (isCoveredByNext ? FADE_FRAMES : 0)} />
					</Sequence>
				);
			})}
		</>
	);
};
