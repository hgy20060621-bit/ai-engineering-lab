"""
LeetCode 283. 移动零 (Move Zeroes)

题意：
给定一个数组 nums，编写一个函数将所有 0 移动到数组的末尾，同时保持非零元素的相对顺序。
必须在不复制数组的情况下「原地」对数组进行操作（直接修改 nums，无返回值）。

目标复杂度：时间 O(n)，空间 O(1)
"""

from __future__ import annotations


def move_zeroes(nums: list[int]) -> None:
    
    left_point = 0

    for right_point in range(len(nums)):

        if nums[right_point] != 0:
            nums[left_point],nums[right_point] = nums[right_point],nums[left_point]
            left_point += 1


# ---------------- 以下为本地自动测试用例 ----------------


def test_standard() -> None:
    nums = [0, 1, 0, 3, 12]
    move_zeroes(nums)
    assert nums == [1, 3, 12, 0, 0]


def test_single_zero() -> None:
    nums = [0]
    move_zeroes(nums)
    assert nums == [0]


def test_no_zero() -> None:
    nums = [1, 2, 3]
    move_zeroes(nums)
    assert nums == [1, 2, 3]


def test_all_zeros() -> None:
    nums = [0, 0, 0]
    move_zeroes(nums)
    assert nums == [0, 0, 0]
