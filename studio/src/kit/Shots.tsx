import {Video} from '@remotion/media';
import type {CSSProperties} from 'react';
import {AbsoluteFill, Easing, Img, interpolate, Sequence, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {cueSeconds, useSceneProps} from '../cues';
import {DRAWINGS, STEP_SECONDS} from '../drawings';
import type {Point, Rect, Shot, ShotShade} from '../episode';
import {AVIATION_AMBER, AVIATION_PAPER, AviationGrid} from './AviationGrid';
import {CREDIT_PLACE, DISCLOSURE_PLACE, FinePrint} from './Labels';

const DISSOLVE_FRAMES = 5;
// the aviation look follows CONTRACT.md as written: every later shot dissolves in and is opaque 0.3 s after its cue
const AVIATION_DISSOLVE_FRAMES = 9;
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

const isOwnPicture = (file: string | undefined) => (file ?? '').includes('/shot-') || file === undefined;

const isStill = (file: string) => /\.(png|jpe?g)$/.test(file);

// Page: a scanned report page fitted on the grid, masks hide page and figure numbers, one sentence is highlighted at its cue.
const PAGE_BOX: Rect = [140, 70, 1640, 890];
// fast enough that a long pre-cue stretch is never read as a frozen picture
const PRE_ZOOM = 0.08;

const pageLayout = (size: Point) => {
	const scale = Math.min(PAGE_BOX[2] / size[0], PAGE_BOX[3] / size[1]);
	const [width, height] = [size[0] * scale, size[1] * scale];
	return {scale, left: PAGE_BOX[0] + (PAGE_BOX[2] - width) / 2, top: PAGE_BOX[1] + (PAGE_BOX[3] - height) / 2, width, height};
};

// a page box after the zoom, in screen pixels, grown by `outset` on every side
const screenBox = (box: {left: number; top: number; width: number; height: number}, scale: number, shift: {x: number; y: number}, cx: number, cy: number, outset: number) => {
	const left = cx + (box.left - cx) * scale + shift.x - outset;
	const top = cy + (box.top - cy) * scale + shift.y - outset;
	return {left, top, width: box.width * scale + 2 * outset, height: box.height * scale + 2 * outset};
};

const PagePicture = ({shot, startFrame}: {shot: Shot; startFrame: number}) => {
	const props = useSceneProps();
	const frame = useCurrentFrame() + startFrame;
	const {fps} = useVideoConfig();
	const layout = pageLayout(shot.pageSize ?? [1700, 2200]);
	const at = ([x, y, w, h]: Rect) => ({left: layout.left + x * layout.scale, top: layout.top + y * layout.scale, width: w * layout.scale, height: h * layout.scale});
	const since = shot.highlightCue ? frame / fps - cueSeconds(props, shot.highlightCue) : -1;
	const lit = interpolate(since, [0, 0.4], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
	const box = shot.highlight ? at(shot.highlight) : null;
	// zoom so the highlighted sentence fills about 1500 px of width, centred, over 0.9 s from the cue
	const zoomIn = interpolate(since, [0, 0.9], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.sin)});
	const target = box ? Math.min(1500 / box.width, 820 / box.height) : 1;
	// before the cue: 1.00 -> 1 + PRE_ZOOM around the highlight; after the zoom: +2% per 10 s around the highlight
	const cueFrame = shot.highlightCue ? Math.round(cueSeconds(props, shot.highlightCue) * fps) : startFrame + 1;
	const pre = 1 + PRE_ZOOM * Math.min(1, Math.max(0, (frame - startFrame) / Math.max(1, cueFrame - startFrame)));
	const drift = 1 + 0.002 * Math.max(0, since - 0.9);
	const scale = since < 0 ? pre : (1 + PRE_ZOOM + (target - 1 - PRE_ZOOM) * zoomIn) * drift;
	const [cx, cy] = box ? [box.left + box.width / 2, box.top + box.height / 2] : [960, 540];
	const shift = {x: (960 - cx) * zoomIn, y: (540 - cy) * zoomIn};
	return (
		<AbsoluteFill>
			<AviationGrid />
			<AbsoluteFill style={{transform: `translate(${shift.x}px, ${shift.y}px) scale(${scale})`, transformOrigin: `${cx}px ${cy}px`}}>
			<Img src={staticFile(shot.page ?? '')} style={{position: 'absolute', left: layout.left, top: layout.top, width: layout.width, height: layout.height}} />
			{(shot.masks ?? []).map((mask, index) => (
				<div key={index} style={{position: 'absolute', ...at(mask), backgroundColor: AVIATION_PAPER}} />
			))}
			{box ? (
				<>
					<div style={{position: 'absolute', left: layout.left, top: layout.top, width: layout.width, height: layout.height, backgroundColor: `rgba(10,21,32,${0.62 * lit})`, clipPath: `polygon(0 0, 100% 0, 100% 100%, 0 100%, 0 ${box.top - layout.top}px, ${box.left - layout.left}px ${box.top - layout.top}px, ${box.left - layout.left}px ${box.top - layout.top + box.height}px, ${box.left - layout.left + box.width}px ${box.top - layout.top + box.height}px, ${box.left - layout.left + box.width}px ${box.top - layout.top}px, 0 ${box.top - layout.top}px)`}} />
				</>
			) : null}
			</AbsoluteFill>
			{box ? <div style={{position: 'absolute', boxSizing: 'border-box', ...screenBox(box, scale, shift, cx, cy, 8), border: `6px solid ${AVIATION_AMBER}`, opacity: lit}} /> : null}
		</AbsoluteFill>
	);
};

const DrawingPicture = ({shot, startFrame}: {shot: Shot; startFrame: number}) => {
	const props = useSceneProps();
	const frame = useCurrentFrame() + startFrame;
	const {fps} = useVideoConfig();
	const Drawing = DRAWINGS[shot.drawing ?? ''];
	if (!Drawing) {
		throw new Error(`Unknown drawing "${shot.drawing}"`);
	}
	const progress = (shot.steps ?? []).map((cue) => interpolate(frame / fps - cueSeconds(props, cue), [0, STEP_SECONDS], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}));
	return (
		<AbsoluteFill>
			<AviationGrid />
			<Drawing progress={progress} />
		</AbsoluteFill>
	);
};

const FilmOnGrid = ({shot, style}: {shot: Shot; style: CSSProperties}) => {
	const {fps} = useVideoConfig();
	// the picture keeps its aspect (default 4:3, the CID film) inside a 1720x968 box, framed by a thin line
	const [aw, ah] = shot.aspect ?? [4, 3];
	const height = Math.min(968, (1720 * ah) / aw);
	const width = (height * aw) / ah;
	const frameStyle: CSSProperties = {filter: style.filter, objectFit: 'contain', width, height, position: 'absolute', left: (1920 - width) / 2, top: (1080 - height) / 2, outline: '3px solid rgba(140,200,255,0.5)'};
	return (
		<AbsoluteFill>
			<AviationGrid />
			{isStill(shot.file ?? '') ? <Img src={staticFile(shot.file ?? '')} style={frameStyle} /> : <Video src={staticFile(shot.file ?? '')} trimBefore={Math.round((shot.startAt ?? 0) * fps)} muted style={frameStyle} />}
		</AbsoluteFill>
	);
};

const ShotPicture = ({shot, frames, dissolves, dissolveFrames, startFrame}: {shot: Shot; frames: number; dissolves: boolean; dissolveFrames: number; startFrame: number}) => {
	const frame = useCurrentFrame();
	const {fps} = useVideoConfig();
	const travel = interpolate(frame, [0, frames], [0, 1], {extrapolateRight: 'clamp', easing: Easing.inOut(Easing.sin)});
	const between = ([from, to]: Point) => from + (to - from) * travel;
	const [focus, focusTo] = [shot.focus ?? CENTRED, shot.focusTo ?? shot.focus ?? CENTRED];
	const [x, y] = [between([focus[0], focusTo[0]]), between([focus[1], focusTo[1]])];
	const style: CSSProperties = {width: 1920, height: 1080, objectFit: 'cover', objectPosition: `${x}% ${y}%`, scale: String(between(shot.zoom ?? NO_ZOOM)), transformOrigin: `${x}% ${y}%`, filter: shot.grade};
	const opacity = dissolves ? interpolate(frame, [0, dissolveFrames], [0, 1], {extrapolateRight: 'clamp'}) : 1;
	return (
		<AbsoluteFill style={{opacity, overflow: 'hidden', backgroundColor: 'rgb(2,9,17)'}}>
			{shot.card ? <AviationGrid /> : shot.page ? <PagePicture shot={shot} startFrame={startFrame} /> : shot.drawing ? <DrawingPicture shot={shot} startFrame={startFrame} /> : shot.fit === 'contain' ? <FilmOnGrid shot={shot} style={style} /> : isStill(shot.file ?? '') ? <Img src={staticFile(shot.file ?? '')} style={style} /> : <Video src={staticFile(shot.file ?? '')} trimBefore={Math.round((shot.startAt ?? 0) * fps)} muted style={style} />}
			<AbsoluteFill style={{background: SHADE[shot.shade ?? (shot.file && shot.fit !== 'contain' ? 'bottom' : 'none')]}} />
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
	const aviation = props.scene.look === 'aviation';
	const dissolveFrames = aviation ? AVIATION_DISSOLVE_FRAMES : DISSOLVE_FRAMES;
	return (
		<>
			{shots.map((shot, index) => {
				const end = index === shots.length - 1 ? durationInFrames : starts[index + 1] + dissolveFrames;
				return (
					<Sequence key={`${shot.file ?? shot.page ?? shot.drawing ?? 'card'}-${index}`} from={starts[index]} durationInFrames={end - starts[index]}>
						<ShotPicture shot={shot} frames={end - starts[index]} dissolves={index > 0 && (aviation || shot.note === shots[index - 1].note)} dissolveFrames={dissolveFrames} startFrame={starts[index]} />
					</Sequence>
				);
			})}
		</>
	);
};
