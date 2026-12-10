"""Shared page list. Content files call page(...) in the order pages should appear.

Markup helpers available in any text:
  [[path/|text]]   link to another page (plain text if that page doesn't exist)
  {{tel}}          tappable phone number      {{arrival}}  typical arrival time
  {{rating}} {{reviews}} {{years}} {{since}} {{hours}} {{email}} {{google}} {{review_link}}
  [CAPITALS]       a fact still to confirm; renders highlighted so it can't go live by accident
"""
PAGES = []


def page(**kw):
    PAGES.append(kw)
