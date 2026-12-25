import {Composition, Still} from 'remotion';
import type {CalculateMetadataFunction} from 'remotion';
import type {SceneProps} from './episode';
import {Scene} from './Scene';
import {Thumbnail} from './Thumbnail';
import type {ThumbnailProps} from './Thumbnail';

const FPS = 30;

const fitDurationToVoice: CalculateMetadataFunction<SceneProps> = ({props}) => ({
	durationInFrames: Math.round((props.leadInSeconds + props.voiceSeconds + props.scene.holdSeconds) * FPS),
});

const EMPTY_THUMBNAIL: ThumbnailProps = {plate: '', words: [], place: {}, size: 200, outline: null, graded: true};

const EMPTY_PROPS: SceneProps = {
	facts: {},
	leadInSeconds: 0.4,
	scene: {id: 'empty', kind: 'film', narration: '', holdSeconds: 1, cues: {}, texts: []},
	words: [],
	voiceSeconds: 1,
	voiceFile: '',
	filmFile: null,
};

export const Root = () => (
	<>
		<Composition id="Scene" component={Scene} calculateMetadata={fitDurationToVoice} defaultProps={EMPTY_PROPS} durationInFrames={FPS} fps={FPS} width={1920} height={1080} />
		<Still id="Thumbnail" component={Thumbnail} defaultProps={EMPTY_THUMBNAIL} width={1920} height={1080} />
	</>
);
