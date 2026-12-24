from impresso.structures import AND, OR, Fuzzy, Soft
from impresso.util.filters import and_or_filter


def test_negated_or_is_an_excluded_or():
    """https://github.com/impresso/impresso-py/issues/26"""
    (language,) = and_or_filter(~OR("de", "en"), "language")

    assert language.context == "exclude"
    assert language.op == "OR"
    assert {item.root for item in language.q} == {"de", "en"}


def test_negated_and_is_an_excluded_and():
    (term,) = and_or_filter(~AND("vente", "vins"), "string")

    assert term.context == "exclude"
    assert term.op == "AND"


def test_chained_filters_keep_operator_context_and_precision():
    term = Fuzzy(OR("one", "two")) & ~Soft(OR("red", "green")) & AND("apple")

    filters = and_or_filter(term, "string")

    assert [(f.op, f.context, f.precision) for f in filters] == [
        ("AND", "include", "exact"),
        ("OR", "exclude", "soft"),
        ("OR", "include", "fuzzy"),
    ]
