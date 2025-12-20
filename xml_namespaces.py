#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
import io
import xml.etree.ElementTree as ET

"""
Handling Namespaces (common in real XML feeds)
"""

feed_xml = """\
<rss xmlns:media="http://search.yahoo.com/mrss/">
  <channel>
    <item>
      <title>News</title>
      <media:thumbnail url="http://example.com/thumb.jpg"/>
    </item>
  </channel>
</rss>
"""


def run_test():
    """
    >>> run_test()
    http://example.com/thumb.jpg
    """

    ns = {"media": "http://search.yahoo.com/mrss/"}
    with io.StringIO(feed_xml) as f:
        tree = ET.parse(f)  # "feed.xml")
        root = tree.getroot()

        for thumb in root.findall(".//media:thumbnail", ns):
            print(thumb.get("url"))


if __name__ == "__main__":
    import doctest

    doctest.testmod()
