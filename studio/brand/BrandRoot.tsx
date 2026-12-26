import {Still} from 'remotion';
import {Avatar, Watermark} from './Avatar';
import {Banner, BANNER} from './Banner';
import {MARK_SIZE} from './Mark';

export const BrandRoot = () => (
	<>
		<Still id="Avatar" component={Avatar} width={MARK_SIZE} height={MARK_SIZE} />
		<Still id="Watermark" component={Watermark} width={MARK_SIZE} height={MARK_SIZE} />
		<Still id="Banner" component={Banner} {...BANNER} />
	</>
);
