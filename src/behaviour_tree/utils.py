import os
import tempfile
import webbrowser

import py_trees
from ansi2html import Ansi2HTMLConverter


def _is_ipython() -> bool:
    # IPython 커널이 살아있으면 Jupyter(또는 IPython 콘솔) 환경으로 판단
    try:
        from IPython import get_ipython

        return get_ipython() is not None
    except ImportError:
        return False


def _make_dot(root: py_trees.behaviour.Behaviour):
    # collapse_decorators=True + with_blackboard_variables=True 조합 시
    # Decorator 자식 노드가 behaviour_id_name_map에 누락되어 KeyError 발생
    # → collapse_decorators=False 로 우회
    return py_trees.display.dot_tree(
        root,
        visibility_level=py_trees.common.VisibilityLevel.ALL,
        collapse_decorators=False,  # Decorator 내부 노드까지 맵에 등록
        with_blackboard_variables=True,  # Blackboard 키 연결선 표시
        with_qualified_names=True,  # 클래스 전체 경로 표시 (e.g. py_trees.composites.Sequence)
    )


def display_tree_struct(root: py_trees.behaviour.Behaviour, **kwargs):
    show_title = kwargs.get("show_title", True)
    show_tree = kwargs.get("show_tree", True)
    show_text = kwargs.get("show_text", True)

    if _is_ipython():
        # Jupyter: IPython.display로 노트북 셀에 인라인 렌더링
        from IPython.display import SVG, Markdown, Pretty, display

        contents = []
        if show_title:
            contents.append(Markdown(f"### {root.name}"))
        if show_tree:
            svg = _make_dot(root).create_svg().decode("utf-8")
            contents.append(SVG(svg))
        if show_text:
            contents.append(Pretty(py_trees.display.ascii_tree(root, show_status=True)))
        display(*contents)

    else:
        # 터미널: title/SVG/ASCII 텍스트를 하나의 HTML로 묶어 브라우저로 오픈
        conv = Ansi2HTMLConverter(inline=True)  # ANSI 색상 코드 → HTML 인라인 스타일로 변환

        sections = []
        if show_title:
            sections.append(f"<h3>{root.name}</h3>")
        if show_tree:
            sections.append(_make_dot(root).create_svg().decode("utf-8"))
        if show_text:
            text = py_trees.display.ascii_tree(root, show_status=True)
            sections.append(f"<pre>{conv.convert(text, full=False)}</pre>")

        html = (
                '<html><head><meta charset="utf-8"></head><body>'
                + "\n".join(sections)
                + "</body></html>"
        )
        # 고정 파일명으로 덮어쓰기 → 호출마다 파일이 쌓이지 않음
        path = os.path.join(tempfile.gettempdir(), "py_trees_display.html")
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
        webbrowser.open(f"file://{path}")
