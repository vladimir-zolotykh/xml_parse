#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
import sys
import io
import xml.etree.ElementTree as ET


config_xml = """\
<config>
  <database host="localhost" port="3306"/>
</config>
"""


def test():
    """
    >>> test()
    <?xml version='1.0' encoding='utf-8'?>
    <config>
      <database host="db.example.com" port="5432" />
    </config>
    """
    with io.StringIO(config_xml) as f:
        tree = ET.parse(f)
        root = tree.getroot()

        db = root.find("database")
        db.set("host", "db.example.com")
        db.set("port", "5432")
        # tree.write(sys.stdout.buffer)
        tree.write(sys.stdout, encoding="unicode", xml_declaration=True)


if __name__ == "__main__":
    import doctest

    doctest.testmod()
