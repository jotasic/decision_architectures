# Decision Architectures

로봇/AI 시스템의 **의사결정 아키텍처**를 학습하고 정리하는 프로젝트입니다.

## Structure

```
decision_architectures/
├── src/
│   └── behaviour_tree/   # py_trees 기반 Behaviour Tree 학습
├── docs/                 # 리서치 및 개념 정리 문서 (추가 예정)
└── pyproject.toml
```

## Setup

Python 3.11과 [uv](https://docs.astral.sh/uv/)가 필요합니다.

```bash
# 저장소 클론
git clone <repo-url>
cd decision_architectures

# Python 3.11 설치 (uv로 관리하는 경우)
uv python install 3.11

# 가상환경 생성 및 의존성 설치
uv venv --python 3.11
uv sync

# 가상환경 활성화
source .venv/bin/activate        # macOS / Linux
.venv\Scripts\activate           # Windows
```

### Jupyter 실행

```bash
jupyter lab
```

`src/` 아래 각 라이브러리 폴더의 노트북(`.ipynb`)을 열어 실행합니다.

## Libraries

| 폴더 | 라이브러리 | 내용 |
|------|-----------|------|
| `src/behaviour_tree/` | [py_trees](https://py-trees.readthedocs.io/) | Behaviour Tree 기본 개념 및 패턴 |

## Docs

`docs/` 폴더에 각 아키텍처별 리서치 내용을 정리할 예정입니다.
