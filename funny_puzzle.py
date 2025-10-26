import heapq

def state_check(state):
    """
    Checks the puzzle's validity and returns the corresponding 'goal' state
    for however many non-zero tiles exist.
    Example:
      If state has 7 tiles, returns [1,2,3,4,5,6,7,0,0]
      If 8 tiles, returns [1,2,3,4,5,6,7,8,0], etc.
    Raises ValueError if the puzzle is invalid (repeats, out of range, etc.)
    """
    if len(state) != 9 or not all(isinstance(x, int) for x in state):
        raise ValueError("State must be a list of 9 integers.")

    nonzeros = [x for x in state if x != 0]
    if not nonzeros:
        raise ValueError("At least one tile must be non-zero.")
    if len(set(nonzeros)) != len(nonzeros):
        raise ValueError("Tiles must not repeat (except 0).")
    if any(not (0 <= x <= 9) for x in state):
        raise ValueError("All tiles must be in [0..9].")

    
    sorted_nonzeros = sorted(nonzeros)
    if sorted_nonzeros != list(range(1, len(nonzeros) + 1)):
        raise ValueError("Non-zero tiles must be consecutive [1..x].")

    # Build the goal
    x = len(nonzeros)  # number of distinct non-zero tiles
    goal = list(range(1, x+1)) + [0]*(9 - x)
    return tuple(goal)

def get_manhattan_distance(from_state, to_state):
    """
    INPUT: 
        Two states (The first one is current state, and the second one is goal state)

    RETURNS:
        A scalar that is the sum of Manhattan distances for all tiles.
    """
    distance = 0
    for i, tile in enumerate(from_state): # i = index of tile
        if tile == 0:
            continue
        p = to_state.index(tile) # p = index of tile in goal state

        r1, c1 = divmod(i, 3)
        r2, c2 = divmod(p, 3)
        # Manhattan distance = |r1 - r2| + |c1 - c2|
        distance += abs(r1 - r2) + abs(c1 - c2)
        
    return distance

def naive_heuristic(from_state, to_state):
    """
    INPUT: 
        Two states (The first one is current state, and the second one is goal state)

    RETURNS:
        0 (but experimenting with other constants is encouraged)
    """
    return 0

def sum_of_squares_distance(from_state, to_state):
    """
    INPUT: 
        Two states (The first one is current state, and the second one is goal state)

    RETURNS:
        A scalar that is the sum of squared distances for all tiles
    """
    distances = 0
    for i, tile in enumerate(from_state):
        if tile == 0:
            continue
        p = to_state.index(tile)

        v1, c1 = divmod(i, 3)
        v2, c2 = divmod(p, 3)

        distances += (v1 - v2)**2 + (c1 - c2)**2
    return distances

def get_succ(state):
    """
    INPUT: 
        A state (list of length 9)

    RETURNS:
        A list of all the valid successors in the puzzle (don't forget to sort the result as done below). 
    """
    
    succ = set()
    direct = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    for idex, value in enumerate(state):
        if value == 0:
            q, c = divmod(idex, 3)
            for dr, dc in direct:
                nq, nc = q + dr, c + dc
                if 0 <= nq < 3 and 0 <= nc < 3:
                    nIndex = nq*3 + nc
                    if state[nIndex] != 0:
                        newState = list(state)
                        newState[idex], newState[nIndex] = newState[nIndex], newState[idex]
                        succ.add(tuple(newState))

    # Sorting into ascending order
    succList = sorted(list(s) for s in succ)
    return succList

def print_succ(state, heuristic=get_manhattan_distance):
    """
    INPUT: 
        A state (list of length 9)

    WHAT IT DOES:
        Prints the list of all the valid successors in the puzzle. 
    """
    
    # Derive the puzzle's "goal" to feed to the heuristic
    goal_state = state_check(state)

    succ_states = get_succ(state)

    for succ_state in succ_states:
        print(succ_state, "h={}".format(heuristic(succ_state,goal_state)))

def solve(state, heuristic=get_manhattan_distance):
    """
    INPUT: 
        An initial state (list of length 9)

    WHAT IT SHOULD DO:
        Prints a path of configurations from initial state to goal state along  h values, number of moves, and max queue number in the format specified in the pdf.
    """
    try:
        goal = state_check(state)
    except ValueError as e:
        # Invalid puzzle
        print(False)
        return

    start = tuple(state)
    startingH = heuristic(state, goal)
    startingG = 0
    startingF = startingG + startingH


    priority = []
    heapq.heappush(priority, (startingF, start, startingG, startingH))

    parents = {start: None}
    valuesG = {start: startingG}
    valuesH = {start: startingH}

    visited = set()
    max_length = 1


    while priority:
        if len(priority) > max_length:
            max_length = len(priority)

        f, cur, g, h = heapq.heappop(priority)
        if cur in visited:
            continue
        visited.add(cur)

        
        if cur == goal:

            path = []
            node = cur
            while node is not None:
                path.append(node)
                node = parents[node]
            path.reverse()

            print(True)
            
            for tupleST in path:
                numMoves = valuesG[tupleST]
                valueH = valuesH[tupleST]
                listST = list(tupleST)
                print(f"{listST} h={valueH} moves: {numMoves}")

            print(f"Max queue length: {max_length}")
            return

  
        for succor in get_succ(cur):
            succT = tuple(succor)

            if succT in visited:
                continue
            succG = g + 1
            
            if (succT not in valuesG) or (succG < valuesG[succT]):
                succH = heuristic(succor, goal)
                valuesG[succT] = succG
                valuesH[succT] = succH
                parents[succT] = cur
                succF = succG + succH

                heapq.heappush(priority, (succF, succT, succG, succH))

    
    print(False)



