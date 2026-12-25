import type {Point} from '../episode';
import handDrawn from '../shapes/hand-drawn.json';
import sharkSlim from '../shapes/shark-slim.json';
import sharkStout from '../shapes/shark-stout.json';
import whaleSide from '../shapes/whale-side.json';
import whaleTop from '../shapes/whale-top.json';

export type Shape = {polygons: Point[][]; heightRatio: number};
type ShapeSource = {polygons: number[][][]; smooth?: boolean};

const SMOOTH_STEPS = 8;

const catmullRom = (points: Point[]): Point[] =>
	points.flatMap((current, index) => {
		const at = (offset: number) => points[(index + offset + points.length) % points.length];
		const [before, next, after] = [at(-1), at(1), at(2)];
		return Array.from({length: SMOOTH_STEPS}, (_, step): Point => {
			const t = step / SMOOTH_STEPS;
			const axis = (k: 0 | 1) =>
				0.5 * (2 * current[k] + (next[k] - before[k]) * t + (2 * before[k] - 5 * current[k] + 4 * next[k] - after[k]) * t * t + (3 * current[k] - before[k] - 3 * next[k] + after[k]) * t * t * t);
			return [axis(0), axis(1)];
		});
	});

const normaliseWidth = (polygons: Point[][]): Shape => {
	const points = polygons.flat();
	const xs = points.map(([x]) => x);
	const ys = points.map(([, y]) => y);
	const [left, top] = [Math.min(...xs), Math.min(...ys)];
	const width = Math.max(...xs) - left;
	const scaled = polygons.map((polygon) => polygon.map(([x, y]): Point => [(x - left) / width, (y - top) / width]));
	return {polygons: scaled, heightRatio: (Math.max(...ys) - top) / width};
};

const prepare = ({polygons, smooth}: ShapeSource): Shape => {
	const typed = polygons as Point[][];
	return normaliseWidth(smooth ? typed.map(catmullRom) : typed);
};

const SHAPES: Record<string, Shape> = Object.fromEntries(
	Object.entries({'shark-slim': sharkSlim, 'shark-stout': sharkStout, 'whale-side': whaleSide, 'whale-top': whaleTop, ...handDrawn} as Record<string, ShapeSource>).map(([name, source]) => [name, prepare(source)]),
);

export const snoutHeight = (shape: Shape) => shape.polygons.flat().reduce((nose, point) => (point[0] < nose[0] ? point : nose))[1];

export const findShape = (name: string): Shape => {
	const shape = SHAPES[name];
	if (!shape) {
		throw new Error(`Unknown shape "${name}". Known: ${Object.keys(SHAPES).join(', ')}`);
	}
	return shape;
};
