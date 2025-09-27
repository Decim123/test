import unittest
import shapelib

class TestShapes(unittest.TestCase):
    def test_circle_area(self):
        circle = shapelib.Circle(5)
        self.assertAlmostEqual(circle.area(), 78.5398163397, places=6)

    def test_triangle_area(self):
        triangle = shapelib.Triangle(3, 4, 5)
        self.assertAlmostEqual(triangle.area(), 6.0, places=6)

    def test_triangle_right_angled(self):
        triangle = shapelib.Triangle(3, 4, 5)
        self.assertTrue(triangle.is_right_angled())
        
    def test_triangle_not_right_angled(self):
        triangle = shapelib.Triangle(3, 4, 6)
        self.assertFalse(triangle.is_right_angled())

    def test_invalid_triangle(self):
        with self.assertRaises(ValueError):
            shapelib.Triangle(1, 1, 3)

    def test_calculate_area_function(self):
        circle = shapelib.Circle(2)
        triangle = shapelib.Triangle(3, 4, 5)
        self.assertAlmostEqual(shapelib.calculate_area(circle), 12.5663706144, places=6)
        self.assertAlmostEqual(shapelib.calculate_area(triangle), 6.0, places=6)

if __name__ == '__main__':
    unittest.main()