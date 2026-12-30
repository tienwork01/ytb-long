import type {ComponentType} from 'react';
import {Degrader} from './Degrader';

// progress[i] is step i's reveal, 0 before its cue, 1 at STEP_SECONDS after it.
export type DrawingProps = {progress: number[]};

export const STEP_SECONDS = 1.2;

export const DRAWINGS: Record<string, ComponentType<DrawingProps>> = {
	degrader: Degrader,
};
