# SPDX-License-Identifier: MIT OR Apache-2.0
# SPDX-FileCopyrightText: The Ferrocene Developers

import os
from collections import defaultdict

from ferrocene_spec.definitions import DefIdNode


def check(app, raise_error):
    occurrences = defaultdict(list)
    for document in sorted(app.env.found_docs):
        doctree = app.env.get_doctree(document)
        for node in doctree.findall(DefIdNode):
            if node["def_kind"] != "paragraph":
                continue
            if not node["def_id"].startswith("fls_"):
                continue
            occurrences[node["def_id"]].append((document, node))

    for paragraph_id in sorted(occurrences):
        nodes = occurrences[paragraph_id]
        if len(nodes) < 2:
            continue
        locations = ", ".join(
            format_location(app, document, node) for document, node in nodes
        )
        raise_error(
            f"duplicate paragraph id '{paragraph_id}' used in: {locations}",
            location=nodes[0][1],
        )


def format_location(app, document, node):
    # Role nodes carry no source/line; the enclosing paragraph does.
    while node is not None and not getattr(node, "source", None):
        node = node.parent
    if node is None:
        return document
    source = node.source
    if source:
        srcdir = getattr(app, "srcdir", None)
        if srcdir:
            source = os.path.relpath(source, srcdir)
    else:
        source = document
    line = getattr(node, "line", None)
    if line:
        return f"{source}:{line}"
    return source
