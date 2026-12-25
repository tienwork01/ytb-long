import type {CSSProperties} from 'react';
import {Easing, interpolate} from 'remotion';
import {useSecondsSinceCue} from '../cues';
import type {SceneSpec, SceneText, TextTone} from '../episode';
import {fontFamily, MUTED_COLOUR, TEXT_COLOUR} from '../theme';

export const headlineStyle: CSSProperties = {
	font: `700 60px/1 ${fontFamily}`,
	letterSpacing: 1.5,
	color: TEXT_COLOUR,
	textShadow: '0 0 12px rgba(0,8,14,0.95), 0 0 34px rgba(0,8,14,0.95), 0 0 60px rgba(0,8,14,0.8)',
	whiteSpace: 'nowrap',
};

const TONE_COLOUR: Record<TextTone, string> = {plain: TEXT_COLOUR, quiet: 'rgb(190,203,211)', accent: 'rgb(246,205,142)'};
const DEFAULT_SIZE = 60;

const Label = ({label}: {label: SceneText}) => {
	const elapsed = useSecondsSinceCue(label.cue);
	const afterEnd = useSecondsSinceCue(label.until);
	const exit = label.until ? interpolate(afterEnd, [0, 0.12], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}) : 1;
	const entrance = interpolate(elapsed, [0, 0.35], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.bezier(0.16, 1, 0.3, 1)});
	return (
		<div
			style={{
				...headlineStyle,
				fontSize: label.size ?? DEFAULT_SIZE,
				color: TONE_COLOUR[label.tone ?? 'plain'],
				position: 'absolute',
				left: label.at[0],
				top: label.at[1],
				opacity: entrance * exit,
				translate: `${(1 - entrance) * -24}px 0px`,
			}}
		>
			{label.text}
		</div>
	);
};

export const DISCLOSURE_PLACE: CSSProperties = {right: 110, top: 56, fontSize: 38};
export const CREDIT_PLACE: CSSProperties = {left: 110, bottom: 50, width: 1300};

export const FinePrint = ({text, place}: {text: string; place: CSSProperties}) => (
	<div style={{position: 'absolute', font: `600 27px/1.2 ${fontFamily}`, ...place, letterSpacing: 0.6, color: MUTED_COLOUR, textShadow: '0 1px 8px rgba(0,8,14,0.9)'}}>{text}</div>
);

export const Labels = ({scene}: {scene: SceneSpec}) => (
	<>
		{scene.texts.map((label) => (
			<Label key={label.text} label={label} />
		))}
		{scene.disclosure ? <FinePrint text={scene.disclosure} place={DISCLOSURE_PLACE} /> : null}
		{scene.credit ? <FinePrint text={scene.credit} place={CREDIT_PLACE} /> : null}
	</>
);
