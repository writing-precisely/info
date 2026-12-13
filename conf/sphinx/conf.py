# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'Writing Precisely'
copyright = '2026 Borys Belinsky (borys.belinsky@protonmail.com). Content licensed under CC BY 4.0.'
author = 'Borys Belinsky'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = []

templates_path = ['templates']
exclude_patterns = ['drafts']



# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'breeze'
html_title = "Writing • Precisely"
# html_theme_options = {'header_tabs': False}
html_static_path = ['static']

# -- Options for social cards ------------------------------------------------
# https://sphinxext-opengraph.readthedocs.io/en/latest/socialcards.html
#
# Breeze draws a preview image for every page with sphinxext-opengraph, which
# uses Matplotlib and the variable Roboto Flex font bundled with it. Matplotlib
# reads only the regular weight of a variable font, so bold titles came out
# regular. Cut fixed regular and bold fonts from the bundled file, cache them in
# the temporary directory, and register both under the name 'Roboto Flex'.

import tempfile
from pathlib import Path

import sphinxext.opengraph
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from matplotlib import font_manager


def register_roboto_flex():
    source = Path(sphinxext.opengraph.__file__).parent / '_static' / 'Roboto-Flex.ttf'
    cache = Path(tempfile.gettempdir()) / f'roboto-flex-{sphinxext.opengraph.__version__}'
    cache.mkdir(exist_ok=True)
    for weight in (400, 700):
        static = cache / f'RobotoFlex-{weight}.ttf'
        if not static.exists():
            font = TTFont(source)
            axes = {axis.axisTag: axis.defaultValue for axis in font['fvar'].axes}
            instantiateVariableFont(font, axes | {'wght': weight}).save(static)
        font_manager.fontManager.addfont(str(static))


register_roboto_flex()
ogp_social_cards = {'font': 'Roboto Flex'}
