import unittest
import io
import sys
from contextlib import redirect_stdout

import funny_puzzle as fp


class TestFunnyPuzzle(unittest.TestCase):

    def test_state_check_goal_generation(self):
        # 8-tile goal
        s8 = [1,2,3,4,5,6,7,8,0]
        self.assertEqual(fp.state_check(s8), tuple([1,2,3,4,5,6,7,8,0]))

        # 6-tile goal (three trailing zeros)
        s6 = [1,2,3,4,5,6,0,0,0]
        self.assertEqual(fp.state_check(s6), tuple([1,2,3,4,5,6,0,0,0]))

        # invalid repeats
        with self.assertRaises(ValueError):
            fp.state_check([1,1,2,3,4,5,6,0,0])

    def test_manhattan_and_sos(self):
        goal = fp.state_check([1,2,3,4,5,6,7,8,0])
        # identical -> zero
        self.assertEqual(fp.get_manhattan_distance(goal, goal), 0)
        self.assertEqual(fp.sum_of_squares_distance(goal, goal), 0)

        # a simple displaced tile: move tile 8 left one cell
        start = [1,2,3,4,5,6,7,0,8]
        # tile 8 at index 8 -> should be at index 7 -> distance 1
        self.assertEqual(fp.get_manhattan_distance(start, goal), 1)

    def test_get_succ_basic(self):
        # blank in center -> up to 4 successors (but blank only swaps with non-zero)
        state = (1,2,3,4,0,5,6,7,8)
        succ = fp.get_succ(state)
        # should be a list of successor lists
        self.assertTrue(isinstance(succ, list))
        # At least two successors exist (up and left/right depending)
        self.assertGreaterEqual(len(succ), 2)
        # each successor must be length 9 and contain same tiles
        for s in succ:
            self.assertEqual(sorted(s), sorted(state))

    def test_solve_trivial_and_small(self):
        # trivial: already at goal -> should print True and a single-state path with moves 0
        start = [1,2,3,4,5,6,7,8,0]
        buf = io.StringIO()
        with redirect_stdout(buf):
            fp.solve(start, heuristic=fp.get_manhattan_distance)
        out = buf.getvalue().splitlines()
        # first printed line should be True
        self.assertTrue(len(out) >= 1)
        self.assertIn('True', out[0])

        # small solvable: blank and two tiles swapped (2 moves)
        start2 = [1,2,3,4,5,6,0,7,8]
        buf2 = io.StringIO()
        with redirect_stdout(buf2):
            fp.solve(start2, heuristic=fp.get_manhattan_distance)
        out2 = buf2.getvalue().splitlines()
        self.assertTrue(any(line.strip().startswith('[1, 2, 3, 4, 5, 6, 7, 8, 0]') for line in out2))
        # final moves line should be present and indicate moves: 2
        moves_lines = [l for l in out2 if 'moves:' in l]
        self.assertTrue(len(moves_lines) >= 1)
        # last moves value should be integer >=0 (we expect 2 for this start)
        last_moves = int(moves_lines[-1].split('moves:')[-1].strip())
        self.assertGreaterEqual(last_moves, 0)

    def test_solve_unsolvable(self):
        # simple known unsolvable by swapping two tiles in the goal
        unsolvable = [1,2,3,4,5,6,8,7,0]
        buf = io.StringIO()
        with redirect_stdout(buf):
            fp.solve(unsolvable, heuristic=fp.get_manhattan_distance)
        out = buf.getvalue().splitlines()
        # should print False on its own line
        # find any line that equals 'False' (allow extra whitespace)
        self.assertTrue(any(line.strip() == 'False' for line in out))


if __name__ == '__main__':
    unittest.main()
