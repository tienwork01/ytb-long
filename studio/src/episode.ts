export type Evidence = 'fossil' | 'inference' | 'faint' | 'reference' | 'measured';
export type Point = [number, number];

export type Fact = {value: number; unit: string; basis: string; source: string};
export type Cue = {word: string; nth: number};
export type SpokenWord = {text: string; start: number; end: number};
export type TextTone = 'plain' | 'quiet' | 'accent';
export type SceneText = {text: string; facts: string[]; cue?: string; at: Point; size?: number; tone?: TextTone; until?: string};

export type ShotShade = 'none' | 'left' | 'bottom' | 'all';
export type Rect = [number, number, number, number];
export type ShotFit = 'cover' | 'contain';
export type Shot = {
	file?: string;
	cue?: string;
	credit?: string;
	grade?: string;
	focus?: Point;
	focusTo?: Point;
	zoom?: Point;
	shade?: ShotShade;
	startAt?: number;
	note?: string;
	fit?: ShotFit;
	aspect?: Point;
	drawing?: string;
	steps?: string[];
	page?: string;
	pageSize?: Point;
	highlight?: Rect;
	highlightCue?: string;
	masks?: Rect[];
	card?: boolean;
};
export type GhostBodyStyle = 'plain' | 'spine';

export type DepthMark = {finenessFact: string; atFraction: number; cue: string};

export type GrowthStep = {fact: string; cue: string};

export type LengthItem = {
	id: string;
	shape: string;
	fact: string;
	fromFact?: string;
	offsetFt?: number;
	evidence: Evidence;
	lane: Point;
	cue?: string;
	depth?: DepthMark;
	body?: GhostBodyStyle;
	growth?: GrowthStep[];
	drawSeconds?: number;
	count?: number;
};

export type LengthMark = {fromFact: string; toFact: string; y: number; cue: string};

export type Clip = {file: string; cue: string; until: string; caption: string; at: Point; credit: string; grade?: string};

type SceneBase = {
	id: string;
	narration: string;
	holdSeconds: number;
	cues: Record<string, Cue>;
	texts: SceneText[];
	disclosure?: string;
	credit?: string;
	clips?: Clip[];
	shots?: Shot[];
	look?: 'aviation';
};

export type LengthsSpec = SceneBase & {kind: 'lengths'; pxPerFt: number; originX: number; rulerY: number; items: LengthItem[]; marks?: LengthMark[]; hideRuler?: boolean};
export type RadiusSpec = SceneBase & {
	kind: 'radius';
	photo: string;
	photoSize: Point;
	photoCentre: Point;
	photoPxPerMm: number;
	centre: Point;
	pxPerMm: number;
	radiusFact: string;
};
export type FilmSpec = SceneBase & {kind: 'film'};
export type ShotsSpec = SceneBase & {kind: 'shots'};

export type GraphReadout = {xFact: string; yFact: string; cue: string};
export type GraphBand = {fromFact: string; toFact: string; cue: string};
export type GraphSpec = SceneBase & {
	kind: 'graph';
	xMax: number;
	yMax: number;
	dots: Point[];
	dotsCue?: string;
	line: {xFact: string; yFact: string; cue?: string; solidUntilX: number};
	readout?: GraphReadout;
	band?: GraphBand;
};

export type Bar = {id: string; fact: string; toFact?: string; fromFact?: string; cue?: string; evidence: Evidence; lane: Point};
export type BarsSpec = SceneBase & {kind: 'bars'; plot: Point; max: number; bars: Bar[]; benchmark?: {fact: string; cue: string}; ticks?: string[]};

export type TallyGroup = {id: string; fact: string; area: [number, number, number, number]; columns: number; cue?: string; evidence: Evidence; drawSeconds?: number};
export type TallySpec = SceneBase & {kind: 'tally'; groups: TallyGroup[]};

export type PulseSpec = SceneBase & {kind: 'pulse'; start: string; spanSeconds: number; beats: number[]};

export type SceneSpec = LengthsSpec | RadiusSpec | FilmSpec | ShotsSpec | GraphSpec | BarsSpec | TallySpec | PulseSpec;

export type SceneProps = {
	facts: Record<string, Fact>;
	leadInSeconds: number;
	scene: SceneSpec;
	words: SpokenWord[];
	voiceSeconds: number;
	voiceFile: string;
	filmFile: string | null;
};
