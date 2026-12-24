# MedGraph

Before drawing a trend, check whether two readings belong on the same axis.
Try `python3 medgraph.py` and `python3 -m unittest` with Python 3.10+.

The input is a single clean line such as `Haemoglobin 14.2 g/dL`. Output
retains the source, names the series, and flags a bound (`<5` is not `5`)
or a row requiring human review. Decimal arithmetic handles explicitly
allowed units. Fasting and post-meal readings stay separate.

This is a small rule-based fixture, not OCR or a validated medical system.
No diagnosis, recommendations or real records. Use fictional data only.
