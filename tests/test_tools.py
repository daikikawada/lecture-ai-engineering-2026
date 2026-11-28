"""ツールのテスト（LLMもAPIキーも使わない）。"""

import json

from app import tools


def test_glossary_ids_are_unique_and_related_links_exist():
    terms = tools.load_glossary()
    ids = [t["id"] for t in terms]
    assert len(ids) == len(set(ids))
    for t in terms:
        for r in t["related"]:
            assert r in ids, f"{t['id']} の related に存在しない id: {r}"


def test_search_finds_term_by_name_and_alias():
    for query in ["LoRA", "lora", "Low-Rank Adaptation"]:
        hits = json.loads(tools.search_glossary(query))
        assert hits[0]["term"] == "LoRA", query


def test_search_finds_course_specific_term():
    hits = json.loads(tools.search_glossary("lecNN-start"))
    assert hits[0]["term"] == "lecNN-start タグ"


def test_search_limits_number_of_results():
    hits = json.loads(tools.search_glossary("エージェント"))
    assert 1 <= len(hits) <= tools.MAX_RESULTS


def test_search_reports_not_found():
    assert "見つかりませんでした" in tools.search_glossary("存在しない用語xyz")


def test_lecture_summary():
    assert "エージェント" in tools.get_lecture_summary(3)
    assert "まだありません" in tools.get_lecture_summary(99)


def test_make_quiz_uses_a_term_from_the_requested_lecture():
    quiz = json.loads(tools.make_quiz(2))
    terms = [term for term in tools.load_glossary() if term["lecture"] == 2]

    assert quiz["question"].startswith("「")
    assert quiz["question"].endswith("」の意味は？")
    selected_term = quiz["question"][1:-6]
    assert any(
        term["term"] == selected_term and term["definition"] == quiz["answer"]
        for term in terms
    )


def test_make_quiz_reports_when_lecture_has_no_terms():
    result = tools.make_quiz(0)

    assert "第0回の用語が見つかりませんでした。" in result
    assert "クイズを作成できる講義回" in result
    assert "これらの講義回から指定してください。" in result


def test_save_learning_log_creates_directory_and_writes_utf8_content(tmp_path, monkeypatch):
    data_dir = tmp_path / "data"
    monkeypatch.setattr(tools, "DATA_DIR", data_dir)
    content = "# 第3回の学習記録\n\nエージェントを学びました。"

    result = tools.save_learning_log(3, content)

    assert (tmp_path / "learning_log" / "lecture_3.md").read_text(
        encoding="utf-8"
    ) == content
    assert result == "第3回の学習記録を保存しました: learning_log/lecture_3.md"


def test_default_question_of_lecture1_is_answerable_from_glossary():
    """第1回の既定の質問（app.ask）は、第3回のエージェントが用語集で正しく答えられること。"""
    from app.ask import DEFAULT_QUESTION

    assert "3レベル" in DEFAULT_QUESTION
    hits = json.loads(tools.search_glossary("3レベル"))
    assert hits[0]["term"] == "宿題の3レベル"


def test_make_quiz_reports_available_lectures():
    available_lectures = sorted({
        term["lecture"]
        for term in tools.load_glossary()
    })

    available = "、".join(
        f"第{n}回" for n in available_lectures
    )

    for lecture in [-1, 0, 99]:
        result = tools.make_quiz(lecture)

        assert (
            f"第{lecture}回の用語が見つかりませんでした。"
            in result
        )
        assert available in result