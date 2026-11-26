from note_size.core.config.color_gradient import blend, gradient_color, is_dark, to_hex

GREY = (212, 212, 212)
GREEN = (144, 238, 144)
PURPLE = (181, 93, 196)
STOPS = [(0, GREY), (10_000, GREEN), (10_000_000, PURPLE)]


def test_no_stops():
    assert gradient_color(123, []) is None


def test_below_first_and_above_last():
    assert gradient_color(0, STOPS) == GREY
    assert gradient_color(50_000_000, STOPS) == PURPLE


def test_exactly_at_stop():
    assert gradient_color(10_000, STOPS) == GREEN


def test_log_scale_middle():
    # 100 KB is halfway between 10 KB and 10 MB on a log scale (10^4 .. 10^5 .. 10^7 → 1/3)
    color = gradient_color(100_000, STOPS)
    assert color == blend(GREEN, PURPLE, 1 / 3)


def test_between_zero_and_first_stop_uses_log():
    # log(max(0, 1)) = 0, so 100 B is halfway to 10 KB (log 100 / log 10^4 = 1/2)
    assert gradient_color(100, STOPS) == blend(GREY, GREEN, 0.5)


def test_hex_and_darkness():
    assert to_hex((255, 0, 16)) == "#ff0010"
    assert is_dark((74, 74, 74))
    assert not is_dark(GREY)
