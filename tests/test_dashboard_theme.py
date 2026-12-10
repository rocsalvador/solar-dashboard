"""Tests for the Dashboard figure theming."""
from dashboard.dashboard import PLOT_THEME, Dashboard
from dashboard.i18n import I18n

# pylint: disable=missing-function-docstring,protected-access


def test_dark_figure_uses_dark_palette():
    t = I18n("en")
    figure = Dashboard._build_figure([0], [50], [100], [200], t, theme="dark")

    assert figure.layout.paper_bgcolor == PLOT_THEME["dark"]["bg"]
    assert figure.data[0].line.color == PLOT_THEME["dark"]["green"]
    assert figure.data[1].line.color == PLOT_THEME["dark"]["red"]


def test_light_is_the_default_theme():
    t = I18n("en")
    figure = Dashboard._build_figure([0], [50], [100], [200], t)

    assert figure.layout.paper_bgcolor == PLOT_THEME["light"]["bg"]
