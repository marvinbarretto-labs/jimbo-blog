"""Independent transcription of Figure 2 in the Barrow Plain Hunt handout."""
import unittest
import hunt


class PlainHuntTest(unittest.TestCase):
    def test_four_bell_course_matches_training_handout(self):
        expected = ['1234', '2143', '2413', '4231', '4321',
                    '3412', '3142', '1324', '1234']
        self.assertEqual(hunt.course(4), expected)


if __name__ == '__main__':
    unittest.main()
