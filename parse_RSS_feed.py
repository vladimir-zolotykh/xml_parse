#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
import io
import xml.etree.ElementTree as ET

rss_xml = """\
<rss version="2.0">
  <channel>
    <title>Example News</title>
    <link>http://example.com</link>
    <description>Latest headlines</description>
    <item>
      <title>Breaking: Market hits record high</title>
      <link>http://example.com/news/market</link>
    </item>
    <item>
      <title>Weather update: Heavy snow expected</title>
      <link>http://example.com/news/weather</link>
    </item>
  </channel>
</rss>
"""


def run():
    """
    >>> run()
    Feed Title: Example News
    - Breaking: Market hits record high (http://example.com/news/market)
    - Weather update: Heavy snow expected (http://example.com/news/weather)
    """
    with io.StringIO(rss_xml) as f:
        tree = ET.parse(f)
        root = tree.getroot()
        channel = root.find("channel")
        print("Feed Title:", channel.find("title").text)

        for item in channel.findall("item"):
            headline = item.find("title").text
            link = item.find("link").text
            print(f"- {headline} ({link})")


if __name__ == "__main__":
    import doctest

    doctest.testmod()
