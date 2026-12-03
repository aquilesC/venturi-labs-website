import json
from pathlib import Path

AUTHOR = 'Aquiles'
SITENAME = 'Venturi Labs'
SITEURL = 'https://www.venturi-labs.eu'

DIRECT_TEMPLATES = ['index', 'sitemap', 'resources', 'notfound']
SITEMAP_SAVE_AS = 'sitemap.xml'
RESOURCES_SAVE_AS = 'resources/index.html'
NOTFOUND_SAVE_AS = '404.html'

MENUITEMS = (
    ('Resources', '/resources/'),
)

PATH = 'content'

STATIC_PATHS = [
    'images',
    'extra/robots.txt',
    'extra/_redirects',
    'extra/_headers',
    'extra/llms.txt',
]

EXTRA_PATH_METADATA = {
    'extra/robots.txt': {'path': 'robots.txt'},
    'extra/_redirects': {'path': '_redirects'},
    'extra/_headers': {'path': '_headers'},
    'extra/llms.txt': {'path': 'llms.txt'},
}

# Serve pages at /slug/ instead of /pages/slug.html
PAGE_URL = '{slug}/'
PAGE_SAVE_AS = '{slug}/index.html'

# Serve articles at /slug/ instead of /slug.html
ARTICLE_URL = '{slug}/'
ARTICLE_SAVE_AS = '{slug}/index.html'

# Curated category hubs with clean trailing-slash URLs
CATEGORY_URL = 'category/{slug}/'
CATEGORY_SAVE_AS = 'category/{slug}/index.html'

# Disable thin/duplicate auto-generated archives (author, tag, year/date, index lists)
AUTHOR_SAVE_AS = ''
AUTHORS_SAVE_AS = ''
TAG_SAVE_AS = ''
TAGS_SAVE_AS = ''
ARCHIVES_SAVE_AS = ''
CATEGORIES_SAVE_AS = ''

THEME = 'theme/venturi'

TIMEZONE = 'Europe/Paris'

DEFAULT_LANG = 'en'

# Feed generation is usually not desired when developing
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

# Disable pagination (templates do not paginate; prevents index2..N duplicate clones)
DEFAULT_PAGINATION = False

# Uncomment following line if you want document-relative URLs when developing
RELATIVE_URLS = True

# Category hub copy (intro, reading path, FAQ), shared with scripts/check_site.py
CATEGORY_HUBS = {
    k: v for k, v in json.loads((Path(__file__).parent / 'category_hubs.json').read_text(encoding='utf-8')).items()
    if not k.startswith('_')
}

# /llms-full.txt: full Markdown of the pillar pages, written at build time by plugins/llms_full.py.
# Keep this list in sync with the "## Guides" section of content/extra/llms.txt.
PLUGIN_PATHS = ['plugins']
PLUGINS = ['llms_full']
LLMS_FULL_PREAMBLE = 'extra/llms.txt'
LLMS_FULL_SLUGS = [
    'economics-commercializing-niche-scientific-instrument',
    'ce-marking-requirements',
    'best-practices-custom-instrument-prototyping-big-science',
    'funding-deep-tech-non-dilutive-grants',
    'asset-carve-outs-vs-spin-offs-a-better-way-to-license-lab-instruments',
    'stop-prototyping-in-labview-why-python-and-pyqt-are-mandatory-for-commercial-hardware',
]
