# SPDX-License-Identifier: MIT OR Apache-2.0
# SPDX-FileCopyrightText: The Ferrocene Developers

import os
import sys
import unittest

sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "exts"))

from docutils import nodes  # noqa: E402
from ferrocene_spec.definitions import DefIdNode  # noqa: E402
from ferrocene_spec_lints import unique_paragraph_ids  # noqa: E402


def make_node(paragraph_id, source, line):
    # Like real doctrees, source/line live on the parent paragraph.
    node = DefIdNode("paragraph", paragraph_id)
    node._test_source = source
    node._test_line = line
    return node


def make_doctree(*paragraph_nodes):
    document = nodes.document(None, None)
    for node in paragraph_nodes:
        paragraph = nodes.paragraph()
        paragraph.source = node._test_source
        paragraph.line = node._test_line
        paragraph += node
        document += paragraph
    return document


class FakeEnv:
    def __init__(self, doctrees):
        self.found_docs = set(doctrees)
        self._doctrees = doctrees

    def get_doctree(self, document):
        return self._doctrees[document]


class FakeApp:
    srcdir = "/spec/src"

    def __init__(self, doctrees):
        self.env = FakeEnv(doctrees)


class UniqueParagraphIdsTest(unittest.TestCase):
    def run_check(self, doctrees):
        errors = []
        unique_paragraph_ids.check(
            FakeApp(doctrees),
            lambda message, location=None: errors.append(message),
        )
        return errors

    def test_unique_ids_pass(self):
        errors = self.run_check(
            {
                "a": make_doctree(make_node("fls_aaa", "/spec/src/a.rst", 3)),
                "b": make_doctree(make_node("fls_bbb", "/spec/src/b.rst", 5)),
            }
        )
        self.assertEqual(errors, [])

    def test_duplicate_id_reports_all_locations(self):
        errors = self.run_check(
            {
                "types-and-traits": make_doctree(
                    make_node("fls_dup", "/spec/src/types-and-traits.rst", 10)
                ),
                "glossary": make_doctree(
                    make_node("fls_dup", "/spec/src/glossary.rst", 20)
                ),
            }
        )
        self.assertEqual(len(errors), 1)
        self.assertIn("duplicate paragraph id 'fls_dup'", errors[0])
        self.assertIn("glossary.rst:20", errors[0])
        self.assertIn("types-and-traits.rst:10", errors[0])


if __name__ == "__main__":
    unittest.main()
