#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
import io
import xml.etree.ElementTree as ET

experiment = """\
<experiment>
  <sample id="A1">
    <measurement type="temperature">37.5</measurement>
    <measurement type="ph">7.2</measurement>
  </sample>
  <sample id="A2">
    <measurement type="temperature">36.8</measurement>
    <measurement type="ph">6.9</measurement>
  </sample>
</experiment>
"""


def main():
    """
    >>> main()
    Sample A1 - temperature: 37.5
    Sample A1 - ph: 7.2
    Sample A2 - temperature: 36.8
    Sample A2 - ph: 6.9
    """
    with io.StringIO(experiment) as f:
        tree = ET.parse(f)
        root = tree.getroot()

        for sample in root.findall("sample"):
            sid = sample.get("id")
            for m in sample.findall("measurement"):
                print(f"Sample {sid} - {m.get('type')}: {m.text}")


if __name__ == "__main__":
    import doctest

    doctest.testmod()
