import {createContext, useContext} from 'react';
import {useCurrentFrame, useVideoConfig} from 'remotion';
import type {SceneProps} from './episode';

const normalise = (word: string) => word.toLowerCase();

export const cueSeconds = ({scene, words, leadInSeconds}: SceneProps, name: string): number => {
	const cue = scene.cues[name];
	if (!cue) {
		throw new Error(`Scene ${scene.id} uses the undefined cue "${name}"`);
	}
	const matches = words.filter(({text}) => normalise(text) === normalise(cue.word));
	const match = matches[cue.nth - 1];
	if (!match) {
		throw new Error(`Scene ${scene.id}: "${cue.word}" is not spoken ${cue.nth} time(s)`);
	}
	return leadInSeconds + match.start;
};

export const ScenePropsContext = createContext<SceneProps | null>(null);

export const useSceneProps = (): SceneProps => {
	const props = useContext(ScenePropsContext);
	if (!props) {
		throw new Error('useSceneProps needs a ScenePropsContext provider');
	}
	return props;
};

export const useSecondsSinceCue = (name: string | undefined): number => {
	const props = useSceneProps();
	const seconds = useCurrentFrame() / useVideoConfig().fps;
	return name === undefined ? Number.POSITIVE_INFINITY : seconds - cueSeconds(props, name);
};
