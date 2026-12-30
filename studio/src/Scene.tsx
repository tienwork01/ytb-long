import {Audio} from '@remotion/media';
import {AbsoluteFill, Sequence, staticFile, useVideoConfig} from 'remotion';
import {ScenePropsContext} from './cues';
import type {SceneProps, SceneSpec} from './episode';
import {AviationGrid} from './kit/AviationGrid';
import {Backdrop} from './kit/Backdrop';
import {Clips} from './kit/Clips';
import {Labels} from './kit/Labels';
import {Shots} from './kit/Shots';
import {BarsScene} from './scenes/BarsScene';
import {FilmScene} from './scenes/FilmScene';
import {GraphScene} from './scenes/GraphScene';
import {LengthsScene} from './scenes/LengthsScene';
import {PulseScene} from './scenes/PulseScene';
import {RadiusScene} from './scenes/RadiusScene';
import {TallyScene} from './scenes/TallyScene';

const Picture = ({scene, filmFile}: {scene: SceneSpec; filmFile: string | null}) => {
	switch (scene.kind) {
		case 'lengths':
			return <LengthsScene scene={scene} />;
		case 'radius':
			return <RadiusScene scene={scene} />;
		case 'film':
			return <FilmScene filmFile={filmFile} />;
		case 'graph':
			return <GraphScene scene={scene} />;
		case 'bars':
			return <BarsScene scene={scene} />;
		case 'tally':
			return <TallyScene scene={scene} />;
		case 'pulse':
			return <PulseScene scene={scene} />;
		case 'shots':
			return null;
	}
};

export const Scene = (props: SceneProps) => {
	const {fps} = useVideoConfig();
	return (
		<ScenePropsContext.Provider value={props}>
			<AbsoluteFill>
				{props.scene.look === 'aviation' ? <AviationGrid /> : <Backdrop />}
				<Shots shots={props.scene.shots ?? []} />
				<Picture scene={props.scene} filmFile={props.filmFile} />
				<Labels scene={props.scene} />
				<Clips clips={props.scene.clips ?? []} />
				{props.voiceFile ? (
					<Sequence from={Math.round(props.leadInSeconds * fps)}>
						<Audio src={staticFile(props.voiceFile)} />
					</Sequence>
				) : null}
			</AbsoluteFill>
		</ScenePropsContext.Provider>
	);
};
