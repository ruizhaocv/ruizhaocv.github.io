from html.parser import HTMLParser
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "_site" / "index.html"


class HomepageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: set[str] = set()
        self.classes: set[str] = set()
        self.image_alts: list[str] = []
        self.images_without_alt: list[str] = []
        self.scripts: list[str] = []
        self.text_parts: list[str] = []
        self.hrefs: list[str] = []

    @property
    def text(self) -> str:
        return " ".join(" ".join(self.text_parts).split())

    def handle_starttag(
        self, tag: str, attrs: list[tuple[str, str | None]]
    ) -> None:
        attributes = dict(attrs)
        if element_id := attributes.get("id"):
            self.ids.add(element_id)
        if class_names := attributes.get("class"):
            self.classes.update(class_names.split())
        if tag == "img":
            alt = attributes.get("alt")
            if alt:
                self.image_alts.append(alt)
            else:
                self.images_without_alt.append(attributes.get("src", "<missing src>"))
        if tag == "script" and (src := attributes.get("src")):
            self.scripts.append(src)
        if tag == "a" and (href := attributes.get("href")):
            self.hrefs.append(href)

    def handle_data(self, data: str) -> None:
        if data.strip():
            self.text_parts.append(data)


class HomepageStructureTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        if not INDEX.exists():
            raise AssertionError("Run `bundle exec jekyll build` before this test")
        cls.parser = HomepageParser()
        cls.parser.feed(INDEX.read_text(encoding="utf-8"))

    def test_uses_the_clean_homepage_shell(self) -> None:
        self.assertIn("main-content", self.parser.ids)
        self.assertIn("site-header", self.parser.classes)
        self.assertIn("site-footer", self.parser.classes)
        self.assertNotIn("masthead", self.parser.classes)
        self.assertNotIn("sidebar", self.parser.classes)

    def test_hero_states_the_research_identity(self) -> None:
        self.assertIn("home", self.parser.ids)
        self.assertIn("Building omni world models", self.parser.text)
        self.assertIn(
            "Generative models that understand, simulate, and interact with the visual world.",
            self.parser.text,
        )

    def test_research_agenda_is_complete(self) -> None:
        self.assertIn("research", self.parser.ids)
        for title in (
            "Intervention",
            "Autonomy",
            "Omni-modality",
            "Efficiency & Downstream",
        ):
            self.assertIn(title, self.parser.text)


if __name__ == "__main__":
    unittest.main()
