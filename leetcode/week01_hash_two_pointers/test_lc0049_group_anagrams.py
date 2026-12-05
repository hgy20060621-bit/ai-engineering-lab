"""
LeetCode 49. 字母异位词分组 (Group Anagrams)

题意：
给你一个字符串数组 strs，请你将「字母异位词」组合在一起，可以按任意顺序返回结果列表。
字母异位词是由重新排列源单词的所有字母得到的新单词（如 "eat", "tea", "ate"）。

目标复杂度：时间 O(n * k log k) 或 O(n * k)，空间 O(n * k)
"""

from __future__ import annotations


def group_anagrams(strs: list[str]) -> list[list[str]]:
    # TODO: 关掉 AI 自动补全，自己手写一遍（提示：collections.defaultdict(list)）
    final_dict : dict[str, list[str]] = {}

    for word in strs:
        key = "".join(sorted(word))
        if key not in final_dict:
            final_dict[key] = [word]
        else:
            final_dict[key].append(word)

    return list(final_dict.values()) 


# ---------------- 以下为本地自动测试用例 ----------------


def _normalize(groups: list[list[str]]) -> list[list[str]]:
    return sorted(sorted(g) for g in groups)


def test_standard() -> None:
    result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    expected = [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]
    assert _normalize(result) == _normalize(expected)


def test_empty_string() -> None:
    assert _normalize(group_anagrams([""])) == [[""]]


def test_single_char() -> None:
    assert _normalize(group_anagrams(["a"])) == [["a"]]


def test_duplicates() -> None:
    assert _normalize(group_anagrams(["", ""])) == [["", ""]]
