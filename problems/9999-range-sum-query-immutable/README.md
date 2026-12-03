# 9999. 区域和检索 - 数组不可变

> Range Sum Query - Immutable · [力扣原题](https://leetcode.cn/problems/range-sum-query-immutable/description/)

| 难度 | 标签 | 语言 | 运行时 | 内存 | 通过时间 |
|---|---|---|---|---|---|
| EASY | 设计/数组/前缀和 | java | 14 ms | 47 MB | 2026-12-02 15:29 |

## 题目描述

给定一个整数数组  `nums`，处理以下类型的多个查询:

	- 计算索引 `left` 和 `right` （包含 `left` 和 `right`）之间的 `nums` 元素的 **和** ，其中 `left <= right`

实现 `NumArray` 类：

	- `NumArray(int[] nums)` 使用数组 `nums` 初始化对象
	- `int sumRange(int left, int right)` 返回数组 `nums` 中索引 `left` 和 `right` 之间的元素的 **总和** ，包含 `left` 和 `right` 两点（也就是 `nums[left] + nums[left + 1] + ... + nums[right]` )

 

**示例 1：**

```
输入：
["NumArray", "sumRange", "sumRange", "sumRange"]
[[[-2, 0, 3, -5, 2, -1]], [0, 2], [2, 5], [0, 5]]
输出：
[null, 1, -1, -3]

解释：
NumArray numArray = new NumArray([-2, 0, 3, -5, 2, -1]);
numArray.sumRange(0, 2); // return 1 ((-2) + 0 + 3)
numArray.sumRange(2, 5); // return -1 (3 + (-5) + 2 + (-1)) 
numArray.sumRange(0, 5); // return -3 ((-2) + 0 + 3 + (-5) + 2 + (-1))
```

 

**提示：**

	- `1 <= nums.length <= 10^4^`
	- `-10^5^ <= nums[i] <= 10^5^`
	- `0 <= left <= right < nums.length`
	- 最多调用 `10^4^` 次 `sumRange`** **方法

## 我的解法

代码见 [`solution.java`](./solution.java)，笔记见 [`notes.md`](./notes.md)。
