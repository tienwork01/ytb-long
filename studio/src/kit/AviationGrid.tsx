import {AbsoluteFill} from 'remotion';

// Aviation look (docs/LUAT_PHONG_CACH_HANG_KHONG.md section 4): navy, 200 px and 40 px grid.
export const AVIATION_NAVY = 'rgb(10,21,32)';
export const AVIATION_LINE = 'rgb(120,190,255)';
export const AVIATION_AMBER = 'rgb(255,179,65)';
export const AVIATION_PAPER = 'rgb(255,255,255)';

// One path per line family: SVG composites a path's stroke once, so a crossing is never brighter than its line.
// Minor lines skip the positions of major lines.
const minor = Array.from({length: 48}, (_, i) => i * 40).filter((v) => v % 200 !== 0);
const major = Array.from({length: 10}, (_, i) => i * 200);

export const AviationGrid = () => (
	<AbsoluteFill style={{backgroundColor: AVIATION_NAVY}}>
		<svg width={1920} height={1080} style={{position: 'absolute'}}>
			<path d={[...minor.map((x) => `M${x + 0.5},0V1080`), ...minor.filter((y) => y < 1080).map((y) => `M0,${y + 0.5}H1920`)].join('')} stroke="rgba(140,200,255,0.045)" strokeWidth={1} fill="none" />
			<path d={[...major.map((x) => `M${x + 1},0V1080`), ...major.filter((y) => y < 1080).map((y) => `M0,${y + 1}H1920`)].join('')} stroke="rgba(140,200,255,0.11)" strokeWidth={2} fill="none" />
		</svg>
	</AbsoluteFill>
);
