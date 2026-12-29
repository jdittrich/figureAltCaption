# -*- coding: utf-8 -*-
from __future__ import unicode_literals

import unittest
from xml.etree import ElementTree

import markdown


class FigureCaptionTest(unittest.TestCase):
    def render(self, source):
        html = markdown.markdown(source, extensions=['figureAltCaption'])
        return ElementTree.fromstring('<root>' + html + '</root>')

    def test_wrapped_caption(self):
        root = self.render('![Wǔhàn is in the south,\nBěijīng in the north.](map.png)')
        self.assertEqual(root.find('figure/img').get('src'), 'map.png')
        self.assertEqual(root.find('figure/figcaption').text.splitlines(),
                         ['Wǔhàn is in the south,', 'Běijīng in the north.'])

    def test_wrapped_reference_caption(self):
        root = self.render('![first line  \nsecond line][map]\n\n[map]: map.png "Map"')
        self.assertEqual(root.find('figure/img').get('title'), 'Map')
        caption = root.find('figure/figcaption')
        self.assertEqual(' '.join(''.join(caption.itertext()).split()),
                         'first line second line')

    def test_image_with_id(self):
        root = self.render('![caption](map.png){map}')
        self.assertEqual(root.find('figure').get('id'), 'map')

    def test_other_paragraph_content(self):
        for suffix in [' text', '\ntext', '\n![other](other.png)']:
            root = self.render('![caption](map.png)' + suffix)
            self.assertIsNone(root.find('figure'))
            self.assertIsNotNone(root.find('p/img'))
