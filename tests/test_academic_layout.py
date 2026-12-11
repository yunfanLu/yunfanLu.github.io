from pathlib import Path
import unittest


STYLESHEET = Path(__file__).resolve().parents[1] / "_sass" / "_lab.scss"


class AcademicLayoutStylesTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.css = STYLESHEET.read_text()

    def test_academic_layout_contract(self):
        """Homepage overrides keep the layout compact and free of landing-page treatment."""
        required_rules = (
            "max-width: 1340px",
            "grid-template-columns: 260px minmax(0, 1fr)",
            "gap: 3.5rem",
            "font-size: 17px",
            "line-height: 1.5",
            "grid-template-columns: 96px minmax(0, 1fr)",
            "padding: 0.5rem 0",
            "@include breakpoint(max-width $medium)",
        )
        for rule in required_rules:
            self.assertIn(rule, self.css)

        self.assertNotIn("radial-gradient", self.css)
        self.assertNotIn("box-shadow:", self.css)
        self.assertNotIn("border-radius: 14px", self.css)


if __name__ == "__main__":
    unittest.main()
