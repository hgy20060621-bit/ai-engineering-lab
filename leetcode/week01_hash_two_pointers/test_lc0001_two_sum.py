"""
LeetCode 1. 两数之和 (Two Sum)

题意：
给定一个整数数组 nums 和一个整数目标值 target，
请你在该数组中找出和为目标值 target 的那两个整数，并返回它们的数组下标。
假设每种输入只会对应一个答案，且不能重复使用同一元素。

目标复杂度：时间 O(n)，空间 O(n)
"""

from __future__ import annotations


def two_sum(nums: list[int], target: int) -> list[int]:
    # TODO: 关掉 AI 自动补全，自己手写一遍（提示：用 dict 记录「数值 -> 下标」
    hashmap = {}
    for i in range(len(nums)):
        complete = target - nums[i]
        if complete in hashmap:
            return [hashmap[complete], i]
        hashmap[nums[i]] = i
    raise ValueError('there is not suitable number')


# ---------------- 以下为本地自动测试用例 ----------------


def test_basic() -> None:
    assert sorted(two_sum([2, 7, 11, 15], 9)) == [0, 1]


def test_middle_pair() -> None:
    assert sorted(two_sum([3, 2, 4], 6)) == [1, 2]


def test_duplicate_values() -> None:
    assert sorted(two_sum([3, 3], 6)) == [0, 1]


def test_negative_numbers() -> None:
    assert sorted(two_sum([-3, 4, 3, 90], 0)) == [0, 2]
