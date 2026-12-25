import type {Point} from '../episode';

const DASH_SHARE = 0.6;

const startAtLeftmost = (polygon: Point[]): Point[] => {
	const start = polygon.reduce((best, [x], index) => (x < polygon[best][0] ? index : best), 0);
	return [...polygon.slice(start), ...polygon.slice(0, start), polygon[start]];
};

const cumulativeLengths = (path: Point[]): number[] => {
	const lengths = [0];
	for (let index = 1; index < path.length; index++) {
		lengths.push(lengths[index - 1] + Math.hypot(path[index][0] - path[index - 1][0], path[index][1] - path[index - 1][1]));
	}
	return lengths;
};

const pointAt = (path: Point[], lengths: number[], distance: number): Point => {
	const next = Math.max(1, lengths.findIndex((length) => length >= distance));
	const span = lengths[next] - lengths[next - 1] || 1;
	const t = (distance - lengths[next - 1]) / span;
	return [path[next - 1][0] + (path[next][0] - path[next - 1][0]) * t, path[next - 1][1] + (path[next][1] - path[next - 1][1]) * t];
};

// Dashes are centred on the snout and the tail tip so the drawn extent equals the true length.
export const dashOutline = (polygon: Point[], period: number): Point[][] => {
	const path = startAtLeftmost(polygon);
	const lengths = cumulativeLengths(path);
	const total = lengths[lengths.length - 1];
	const tip = lengths[path.reduce((best, [x], index) => (x > path[best][0] ? index : best), 0)];
	const centres = [[0, tip], [tip, total]].flatMap(([from, to]) => {
		const count = Math.max(1, Math.round((to - from) / period));
		return Array.from({length: count}, (_, index) => from + ((to - from) * index) / count);
	});
	const half = (period * DASH_SHARE) / 2;
	const samples = [-1, -0.5, 0, 0.5, 1];
	return centres.map((centre) => samples.map((offset) => pointAt(path, lengths, (centre + offset * half + total) % total)));
};
