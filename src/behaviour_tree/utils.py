import py_trees
from IPython.display import SVG, Markdown, Pretty, display


def display_tree_struct(root: py_trees.behaviour.Behaviour, **kwargs):
    show_title = kwargs.get("show_title", True)
    show_tree = kwargs.get("show_tree", True)
    show_text = kwargs.get("show_text", True)

    contents = []

    if show_title:
        contents.append(Markdown(f"### {root.name}"))

    if show_tree:
        dot = py_trees.display.dot_tree(
            root,
            visibility_level=py_trees.common.VisibilityLevel.ALL,
            collapse_decorators=True,
            with_blackboard_variables=True,
            with_qualified_names=True,
        )
        svg = dot.pipe(format="svg", encoding="utf-8")
        contents.append(SVG(svg))

    if show_text:
        text = py_trees.display.ascii_tree(root, show_status=True)
        contents.append(Pretty(text))

    return display(*contents)
