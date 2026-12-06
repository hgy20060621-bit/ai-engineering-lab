"""
LeetCode 128. 最长连续序列 (Longest Consecutive Sequence)

题意：
给定一个未排序的整数数组 nums，找出数字连续的最长序列（不要求序列元素在原数组中连续）的长度。
必须设计并实现时间复杂度为 O(n) 的算法（不能直接 sort）。

目标复杂度：时间 O(n)，空间 O(n)
"""

from __future__ import annotations


def longest_consecutive(nums: list[int]) -> int:
    # TODO: 关掉 AI 自动补全，自己手写一遍（提示：先转 set，只从序列起点 x-1 不在 set 时往后数）
    max_length = 0
    set_form = set(nums)

    for num in set_form:

        if num+1 in set_form:
            continue
            
        current_length = 1
        curr = num
        while curr-1 in set_form:
            current_length += 1
            curr = curr - 1
        max_length = max(max_length, current_length)

    return max_length


# ---------------- 以下为本地自动测试用例 ----------------


def test_standard() -> None:
    assert longest_consecutive([100, 4, 200, 1, 3, 2]) == 4


def test_with_duplicates_and_zero() -> None:
    assert longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9


def test_empty() -> None:
    assert longest_consecutive([]) == 0


def test_single_and_negative() -> None:
    assert longest_consecutive([-2, -1, 0, 1]) == 4
    assert longest_consecutive([42]) == 1
