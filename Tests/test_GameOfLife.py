import unittest
from GameOfLife import GameOfLife, Cell

class TestGameOfLife(unittest.TestCase):
    def setUp(self):
        self.N = 15
        self.conway = GameOfLife(self.N)

    def test_game_of_life(self):
        self.assertIsInstance(self.conway, GameOfLife)

    def test_game_of_life_has_grid_with_cells(self):
        self.assertTrue(len(self.conway.grid), self.N * self.N)
        for cell in self.conway.grid:
            self.assertIsInstance(cell, Cell)

    def test_draw_grid(self):
        self.conway.update_grid()

    def test_grid_has_random_live_cells(self):
        self.assertIn('Alive', [cell.status for cell in self.conway.grid])


class TestCell(unittest.TestCase):
    def setUp(self):
        self.cell = Cell(0, 0)

    def test_cell_status(self):
        self.assertTrue(self.cell.status == 'Dead')

    def test_cell_coordinates(self):
        self.assertIn('x', dir(self.cell))
        self.assertIn('y', dir(self.cell))

    def test_cell_has_neighbours(self):
        self.assertEqual(len(list(self.cell.neighbours())), 8)
        for cell in self.cell.neighbours():
            self.assertIn(cell.x, range(-1,2))        
            self.assertIn(cell.y, range(-1,2))        




if __name__ == '__main__':
    unittest.main()