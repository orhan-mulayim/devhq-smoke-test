import re
from html.parser import HTMLParser
from pathlib import Path

import pytest

INDEX_PATH = Path(__file__).resolve().parents[1] / "index.html"
HIDDEN_TAGS = {"head", "title", "script", "style"}
URL_ATTRIBUTES = ("src", "href", "action")
EXTERNAL_URL = re.compile(r"^\s*(https?:)?//", re.IGNORECASE)


class _PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.events = []
        self.scripts = []
        self._hidden_depth = 0
        self._in_script = False

    def handle_starttag(self, tag, attrs):
        attributes = {name: value or "" for name, value in attrs}
        self.events.append(("tag", tag, attributes))
        if tag in HIDDEN_TAGS:
            self._hidden_depth += 1
        if tag == "script":
            self.scripts.append({"attributes": attributes, "body": ""})
            self._in_script = True

    def handle_endtag(self, tag):
        if tag in HIDDEN_TAGS:
            self._hidden_depth -= 1
        if tag == "script":
            self._in_script = False

    def handle_data(self, data):
        if self._in_script:
            self.scripts[-1]["body"] += data
        elif self._hidden_depth == 0 and data.strip():
            self.events.append(("text", data.strip(), {}))


@pytest.fixture(scope="module")
def page():
    parser = _PageParser()
    parser.feed(INDEX_PATH.read_text(encoding="utf-8"))
    parser.close()
    return parser


def _tags(page, name):
    return [(index, attributes) for index, (kind, tag, attributes) in enumerate(page.events)
            if kind == "tag" and tag == name]


def _visible_texts(page):
    return [text for kind, text, _ in page.events if kind == "text"]


def _first_index_of_text(page, expected):
    for index, (kind, text, _) in enumerate(page.events):
        if kind == "text" and text == expected:
            return index
    raise AssertionError(f"visible text {expected!r} not found")


def _label_texts_by_target(page):
    labels = {}
    for index, (kind, tag, attributes) in enumerate(page.events):
        if kind == "tag" and tag == "label":
            labels[attributes.get("for")] = page.events[index + 1][1]
    return labels


def test_index_html_exists_at_repository_root():
    assert INDEX_PATH.is_file()


def test_page_declares_turkish_language(page):
    html_tags = _tags(page, "html")
    assert len(html_tags) == 1
    assert html_tags[0][1].get("lang") == "tr"


def test_hello_world_text_is_visible(page):
    assert "Hello world" in _visible_texts(page)


def test_page_has_exactly_two_number_inputs(page):
    inputs = _tags(page, "input")
    assert len(inputs) == 2
    assert all(attributes.get("type") == "number" for _, attributes in inputs)


def test_number_inputs_have_distinct_ids(page):
    ids = [attributes.get("id") for _, attributes in _tags(page, "input")]
    assert all(ids)
    assert len(set(ids)) == 2


def test_number_inputs_are_placed_below_hello_world(page):
    hello_index = _first_index_of_text(page, "Hello world")
    assert all(index > hello_index for index, _ in _tags(page, "input"))


def test_number_inputs_accept_decimal_values(page):
    for _, attributes in _tags(page, "input"):
        assert attributes.get("step") == "any"


def test_number_inputs_have_turkish_labels(page):
    labels = _label_texts_by_target(page)
    for _, attributes in _tags(page, "input"):
        assert "sayı" in labels[attributes["id"]]


def test_exactly_one_button_with_turkish_text(page):
    buttons = _tags(page, "button")
    assert len(buttons) == 1
    button_index, button_attributes = buttons[0]
    assert button_attributes.get("type") == "button"
    assert page.events[button_index + 1] == ("text", "Topla", {})


def test_result_element_is_on_the_page(page):
    results = [attributes for _, attributes in _tags(page, "p") if attributes.get("id") == "sonuc"]
    assert len(results) == 1


def test_script_wires_button_click_to_both_inputs_and_result(page):
    assert len(page.scripts) == 1
    body = page.scripts[0]["body"]
    for element_id in ("birinci", "ikinci", "topla", "sonuc"):
        assert f'getElementById("{element_id}")' in body
    assert 'addEventListener("click"' in body


def test_script_guards_against_empty_or_non_numeric_input(page):
    body = page.scripts[0]["body"]
    assert "isFinite" in body
    assert 'value === ""' in body
    assert "Lütfen iki kutuya da geçerli bir sayı girin." in body


def test_script_is_inline_only(page):
    assert all("src" not in script["attributes"] for script in page.scripts)


def test_page_has_no_stylesheet_links(page):
    assert _tags(page, "link") == []


def test_page_references_no_external_resources(page):
    for kind, _, attributes in page.events:
        if kind != "tag":
            continue
        for name in URL_ATTRIBUTES:
            assert not EXTERNAL_URL.match(attributes.get(name, ""))
    assert not any("@import" in script["body"] for script in page.scripts)


def test_visible_ui_text_is_turkish(page):
    english_words = {"sum", "add", "result", "submit", "total", "first", "second"}
    for text in _visible_texts(page):
        if text == "Hello world":
            continue
        words = set(re.findall(r"[a-zA-Z]+", text.lower()))
        assert not english_words & words
