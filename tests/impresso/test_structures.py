import pytest

from impresso.structures import AND, OR, Exact, Fuzzy, Partial, Soft


def test_and_or_chain():
    a = AND("apple", "banana")
    b = OR("one", "two")
    c = AND("red", "green")

    abc = a & b & c

    print(abc, abc.chain)
    assert abc.chain == [b, a]
    assert set(abc) == set(c)


@pytest.mark.parametrize("klass", [AND, OR])
def test_invert_keeps_operator(klass):
    original = klass("de", "en")
    inverted = ~original

    assert isinstance(inverted, klass)
    assert inverted.op == original.op
    assert set(inverted) == {"de", "en"}
    assert inverted.inverted is True
    assert original.inverted is False


def test_double_invert_restores_term_set():
    result = ~~OR("de", "en")

    assert result.op == "OR"
    assert result.inverted is False


@pytest.mark.parametrize(
    "wrapper, precision",
    [(Fuzzy, "fuzzy"), (Soft, "soft"), (Exact, "exact"), (Partial, "partial")],
)
def test_invert_keeps_precision(wrapper, precision):
    assert (~wrapper(OR("one", "two"))).precision == precision


def test_and_keeps_precision_of_each_term_set():
    result = Fuzzy(AND("apple")) & Soft(OR("one", "two")) & Partial(OR("red"))

    assert result.precision == "partial"
    assert [item.precision for item in result.chain] == ["soft", "fuzzy"]


def test_invert_does_not_share_chain():
    original = AND("apple") & OR("one", "two")
    inverted = ~original

    assert inverted.chain == original.chain
    assert inverted.chain is not original.chain
