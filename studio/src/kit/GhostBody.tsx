import {useEffect, useState} from 'react';
import {continueRender, delayRender, staticFile} from 'remotion';
import type {Evidence, GhostBodyStyle} from '../episode';
import {snoutHeight} from './shapes';
import type {Shape} from './shapes';

const SPRITE_HEIGHT_SHARE = 1040 / 2400;
const FAINT_OPACITY = 0.5;
const MID_GREY = 'grayscale(1) contrast(0.62) brightness(1.3)';

type GhostBodyProps = {shapeName: string; shape: Shape; style: GhostBodyStyle; evidence: Evidence; width: number; drawn: number};

export const GhostBody = ({shapeName, shape, style, evidence, width, drawn}: GhostBodyProps) => {
	const [loading] = useState(() => delayRender(`Loading the body of ${shapeName}`));
	const finishLoading = () => continueRender(loading);
	useEffect(() => () => continueRender(loading), [loading]);
	const height = width * SPRITE_HEIGHT_SHARE;
	const file = `assets/body-${shapeName}${style === 'spine' ? '-spine' : ''}.png`;
	const tint = shapeName.startsWith('whale-') ? MID_GREY : undefined;
	const opacity = drawn * (evidence === 'faint' ? FAINT_OPACITY : 1);
	return <image href={staticFile(file)} x={0} y={snoutHeight(shape) * width - height / 2} width={width} height={height} opacity={opacity} preserveAspectRatio="none" style={{filter: tint}} onLoad={finishLoading} />;
};
