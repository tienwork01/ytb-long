import {Video} from '@remotion/media';
import {AbsoluteFill, staticFile} from 'remotion';

export const FilmScene = ({filmFile}: {filmFile: string | null}) => {
	if (!filmFile) {
		return null;
	}
	return (
		<AbsoluteFill>
			<Video src={staticFile(filmFile)} muted style={{width: 1920, height: 1080}} />
			<AbsoluteFill style={{background: 'linear-gradient(90deg, rgba(0,6,12,0.5) 0%, rgba(0,6,12,0) 48%)'}} />
			<AbsoluteFill style={{background: 'radial-gradient(75% 75% at 50% 48%, rgba(0,0,0,0) 55%, rgba(0,6,12,0.55) 100%)'}} />
		</AbsoluteFill>
	);
};
