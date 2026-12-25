#!/usr/bin/env bash
set -u
studio="$(cd "$(dirname "$0")/../.." && pwd)"
shot="$1"
frames="$2"
folder="$studio/build/shots3d/$shot"
last="$folder/$(printf '%05d' $((frames - 1))).png"
gpu_limit_mib=2300
rounds=8
look=(${SHOT_LOOK:+--look "$SHOT_LOOK"})
if ! "$studio/.venv/bin/python" "$studio/pipeline/shots3d/sample.py" "$shot" --frames "$frames" "${look[@]}" --may-render; then
	echo "FAIL $shot: make a sample with pipeline/shots3d/sample.py and have it approved first" >&2
	exit 1
fi
exec 9>> "$studio/build/machine.lock"
flock --shared 9
mkdir -p "$folder"

rendering() { pgrep -f "blender --background.*--shot $shot " > /dev/null; }
gpu_busy() { [ "$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits)" -gt "$gpu_limit_mib" ]; }

while rendering || { [ "${3:-}" = "--queued" ] && [ ! -e "$last" ]; }; do sleep 10; done
for ((round = 0; round <= rounds; round++)); do
	if "$studio/.venv/bin/python" "$studio/pipeline/shots3d/broken_frames.py" "$folder" --frames "$frames" --discard; then
		cd "$studio" && exec .venv/bin/python pipeline/shots3d/encode_shot.py --frames "build/shots3d/$shot" --count "$frames"
	fi
	[ "$round" -eq "$rounds" ] && break
	while gpu_busy; do sleep 7; done
	blender --background --factory-startup --python-exit-code 1 --python "$studio/blender/render_shot.py" -- --shot "$shot" --frames "$frames" "${look[@]}" --out "$folder" >> "$folder.log" 2>&1
done
echo "FAIL $shot" >&2
exit 1
