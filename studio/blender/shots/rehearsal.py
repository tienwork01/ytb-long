def between_frames(values, position):
    last = len(values) - 1
    position = min(max(position, 0.0), float(last))
    earlier = int(position + 1e-6)
    share = position - earlier
    if share < 1e-6:
        return values[earlier]
    return values[earlier] + (values[earlier + 1] - values[earlier]) * share
