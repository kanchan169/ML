my_moves = []
last_play = current_play = 'S'
opponent_flags = [False, False, False, False]
beats = {'P': 'R', 'R': 'S', 'S': 'P'}
quincy_idx = -1
sequence_tracker = [{
    "RR": 0, "RP": 0, "RS": 0,
    "PR": 0, "PP": 0, "PS": 0,
    "SR": 0, "SP": 0, "SS": 0
}]

def player(opponent_prev, opponent_hist=[]):
    global my_moves, last_play, current_play, opponent_flags, beats, quincy_idx, sequence_tracker
    opponent_hist.append(opponent_prev)
    my_moves.append(last_play)

    # Detect Quincy
    if len(set(opponent_flags)) == 1 and opponent_hist[-5:] == ['R','P','P','S','R']:
        opponent_flags[0] = True
    if opponent_flags[0]:
        if len(opponent_hist) % 1000 == 0:
            opponent_flags[:] = [False]*4
            opponent_hist.clear()
        quincy_pattern = ['P','S','S','R','P']
        quincy_idx = (quincy_idx + 1) % 5
        return quincy_pattern[quincy_idx]

    # Detect Abbey
    if len(set(opponent_flags)) == 1 and opponent_hist[-5:] == ['P','P','R','R','R']:
        opponent_flags[1] = True
    if opponent_flags[1]:
        seq = ''.join(my_moves[-2:])
        if len(seq) == 2:
            sequence_tracker[0][seq] += 1
        options = [last_play + x for x in 'RPS']
        sub_seq = {k: sequence_tracker[0][k] for k in options if k in sequence_tracker[0]}
        pred = max(sub_seq, key=sub_seq.get)[-1]
        if len(opponent_hist) % 1000 == 0:
            opponent_flags[:] = [False]*4
            opponent_hist.clear()
            sequence_tracker = [{k:0 for k in sequence_tracker[0]}]
        last_play = beats[pred]
        return last_play

    # Detect Kris
    if len(set(opponent_flags)) == 1 and opponent_hist[-5:] == ['P','R','R','R','R']:
        opponent_flags[2] = True
    if opponent_flags[2]:
        if len(opponent_hist) % 1000 == 0:
            opponent_flags[:] = [False]*4
            opponent_hist.clear()
        last_play = beats[last_play]
        return last_play

    # Detect Mrugesh
    if len(set(opponent_flags)) == 1 and opponent_hist[-5:] == ['R','R','R','R','R']:
        opponent_flags[3] = True
    if opponent_flags[3]:
        if len(opponent_hist) == 1000:
            opponent_flags[:] = [False]*4
            opponent_hist.clear()
        recent = my_moves[-10:]
        freq = max(set(recent), key=recent.count)
        last_play = beats[freq]
        return last_play

    last_play = current_play
    return last_play
