# 9999. 字母异位词分组

> Group Anagrams · [力扣原题](https://leetcode.cn/problems/group-anagrams/description/)

| 难度 | 标签 | 语言 | 运行时 | 内存 | 通过时间 |
|---|---|---|---|---|---|
| MEDIUM | 数组/哈希表/字符串/排序 | java | 8 ms | 46.8 MB | 2025-10-09 20:03 |

## 题目描述

给你一个字符串数组，请你将 字母异位词 组合在一起。可以按任意顺序返回结果列表。

 

**示例 1:**

**输入:** strs = ["eat", "tea", "tan", "ate", "nat", "bat"]

**输出: **[["bat"],["nat","tan"],["ate","eat","tea"]]

**解释：**

	- 在 strs 中没有字符串可以通过重新排列来形成 `"bat"`。
	- 字符串 `"nat"` 和 `"tan"` 是字母异位词，因为它们可以重新排列以形成彼此。
	- 字符串 `"ate"` ，`"eat"` 和 `"tea"` 是字母异位词，因为它们可以重新排列以形成彼此。

**示例 2:**

**输入:** strs = [""]

**输出: **[[""]]

**示例 3:**

**输入:** strs = ["a"]

**输出: **[["a"]]

 

**提示：**

	- `1 <= strs.length <= 10^4^`
	- `0 <= strs[i].length <= 100`
	- `strs[i]` 仅包含小写字母

## 我的解法

代码见 [`solution.java`](./solution.java)，笔记见 [`notes.md`](./notes.md)。
